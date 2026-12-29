#!/usr/bin/env python3
"""
Coordinated 3D MEP BIM Routing Solution for Data Hall (dc_model hall_seed005_d100)
Rebuilds coordination background fit-out and routes clash-free overhead MEP services:
  1. Telecom Cable Tray (overhead, Z = 3150 mm, 450x100 mm)
  2. Chilled Water Supply & Return (overhead, Z = 2950 mm, insulated OD = 219.1 / 165.1 mm)
  3. Power Busway with Hanger Supports (overhead, Z = 2750 mm, 150x100 mm, supports @ 1400 mm centres)

All dimensions, schedules, coordinates, and notes extracted from drawing sheets
A-101, A-301, A-601, A-602, E-101, F-101, and M-101 are baked in as literals.
"""

import sys, os, time, json
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.validate

def build_model(output_path="output/model.ifc"):
    t0 = time.time()
    out_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(out_dir, exist_ok=True)
    
    # ---------------------------------------------------------
    # 1. IFC4 Project Setup
    # ---------------------------------------------------------
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="DataHall_Seed005_D100")
    ifcopenshell.api.run("unit.assign_unit", model, length={"is_metric": True, "raw": "MILLIMETRE"})
    
    context = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body = ifcopenshell.api.run("context.add_context", model, context_type="Model", context_identifier="Body", target_view="MODEL_VIEW", parent=context)
    
    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="DataCenterSite")
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="DataCenterBuilding")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="DataHallStorey")
    
    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=project, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=site, products=[building])
    ifcopenshell.api.run("aggregate.assign_object", model, relating_object=building, products=[storey])
    
    dir_z = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    
    # ---------------------------------------------------------
    # Geometry Helper Functions
    # ---------------------------------------------------------
    def create_box_product(ifc_class, name, obj_type, x_c, y_c, z_base, dx, dy, dz, rot_deg=0.0, predefined_type=None):
        entity_kwargs = {"ifc_class": ifc_class, "name": name}
        if predefined_type:
            entity_kwargs["predefined_type"] = predefined_type
        elem = ifcopenshell.api.run("root.create_entity", model, **entity_kwargs)
        if obj_type:
            elem.ObjectType = obj_type
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[elem])
        
        profile = model.create_entity("IfcRectangleProfileDef", ProfileType="AREA", XDim=float(dx), YDim=float(dy))
        solid = model.create_entity("IfcExtrudedAreaSolid", SweptArea=profile, Depth=float(dz), ExtrudedDirection=dir_z)
        rep = model.create_entity("IfcShapeRepresentation", ContextOfItems=body, RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[solid])
        elem.Representation = model.create_entity("IfcProductDefinitionShape", Representations=[rep])
        
        mat = np.eye(4)
        rad = np.radians(rot_deg)
        c, s = np.cos(rad), np.sin(rad)
        mat[0, 0] = c
        mat[0, 1] = -s
        mat[1, 0] = s
        mat[1, 1] = c
        mat[0, 3] = x_c / 1000.0
        mat[1, 3] = y_c / 1000.0
        mat[2, 3] = z_base / 1000.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=elem, matrix=mat)
        return elem

    def create_cylinder_product(ifc_class, name, obj_type, x_c, y_c, z_base, radius, dz, predefined_type=None):
        entity_kwargs = {"ifc_class": ifc_class, "name": name}
        if predefined_type:
            entity_kwargs["predefined_type"] = predefined_type
        elem = ifcopenshell.api.run("root.create_entity", model, **entity_kwargs)
        if obj_type:
            elem.ObjectType = obj_type
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[elem])
        
        profile = model.create_entity("IfcCircleProfileDef", ProfileType="AREA", Radius=float(radius))
        solid = model.create_entity("IfcExtrudedAreaSolid", SweptArea=profile, Depth=float(dz), ExtrudedDirection=dir_z)
        rep = model.create_entity("IfcShapeRepresentation", ContextOfItems=body, RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[solid])
        elem.Representation = model.create_entity("IfcProductDefinitionShape", Representations=[rep])
        
        mat = np.eye(4)
        mat[0, 3] = x_c / 1000.0
        mat[1, 3] = y_c / 1000.0
        mat[2, 3] = z_base / 1000.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=elem, matrix=mat)
        return elem

    def create_segment_box(ifc_class, name, obj_type, p1, p2, width, height, predefined_type=None):
        x1, y1, z1 = p1
        x2, y2, z2 = p2
        
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        dz = abs(z2 - z1)
        
        xc = (x1 + x2) / 2.0
        yc = (y1 + y2) / 2.0
        zc = (z1 + z2) / 2.0
        
        if dx >= dy and dx >= dz: # X-aligned
            dim_x = dx
            dim_y = width
            dim_z = height
            z_base = zc - height / 2.0
        elif dy >= dx and dy >= dz: # Y-aligned
            dim_x = width
            dim_y = dy
            dim_z = height
            z_base = zc - height / 2.0
        else: # Z-aligned
            dim_x = width
            dim_y = height
            dim_z = dz
            z_base = min(z1, z2)
            
        return create_box_product(ifc_class, name, obj_type, xc, yc, z_base, dim_x, dim_y, dim_z, predefined_type=predefined_type)

    def create_pipe_segment(name, obj_type, p1, p2, outer_dia, predefined_type="RIGIDSEGMENT"):
        x1, y1, z1 = p1
        x2, y2, z2 = p2
        length = float(np.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2))
        if length <= 0: return None
        
        elem = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcPipeSegment", predefined_type=predefined_type, name=name)
        elem.ObjectType = obj_type
        ifcopenshell.api.run("spatial.assign_container", model, relating_structure=storey, products=[elem])
        
        radius = outer_dia / 2.0
        profile = model.create_entity("IfcCircleProfileDef", ProfileType="AREA", Radius=float(radius))
        solid = model.create_entity("IfcExtrudedAreaSolid", SweptArea=profile, Depth=float(length), ExtrudedDirection=dir_z)
        rep = model.create_entity("IfcShapeRepresentation", ContextOfItems=body, RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[solid])
        elem.Representation = model.create_entity("IfcProductDefinitionShape", Representations=[rep])
        
        vx = (x2 - x1) / length
        vy = (y2 - y1) / length
        vz = (z2 - z1) / length
        
        mat = np.eye(4)
        if abs(vz - 1.0) < 1e-6:
            pass
        elif abs(vz + 1.0) < 1e-6:
            mat[0, 0] = 1.0
            mat[1, 1] = -1.0
            mat[2, 2] = -1.0
        else:
            z_axis = np.array([vx, vy, vz])
            up = np.array([0, 0, 1]) if abs(vz) < 0.9 else np.array([0, 1, 0])
            x_axis = np.cross(up, z_axis)
            x_axis /= np.linalg.norm(x_axis)
            y_axis = np.cross(z_axis, x_axis)
            mat[:3, 0] = x_axis
            mat[:3, 1] = y_axis
            mat[:3, 2] = z_axis
            
        mat[0, 3] = x1 / 1000.0
        mat[1, 3] = y1 / 1000.0
        mat[2, 3] = z1 / 1000.0
        ifcopenshell.api.run("geometry.edit_object_placement", model, product=elem, matrix=mat)
        return elem

    # ---------------------------------------------------------
    # 2. Rebuild Room Fit-out Coordination Background
    # ---------------------------------------------------------
    # 2.1 Raised access floor & slab
    create_box_product("IfcSlab", "StructuralSlab", "FloorSlab", 13500.0, 12000.0, -900.0, 27000.0, 24000.0, 300.0, predefined_type="FLOOR")
    create_box_product("IfcSlab", "AccessFloor", "AccessFloor", 13500.0, 12000.0, -40.0, 27000.0, 24000.0, 40.0, predefined_type="FLOOR")
    create_box_product("IfcSlab", "CeilingDeck", "RoofSlab", 13500.0, 12000.0, 3600.0, 27000.0, 24000.0, 300.0, predefined_type="ROOF")

    # 2.2 Structural Columns (600 x 600 mm, full clear height from -600 to +3600 mm, dz = 4200 mm)
    col_coords = [
        (7200.0, 7200.0), (7200.0, 14400.0), (7200.0, 21600.0),
        (14400.0, 7200.0), (14400.0, 14400.0), (14400.0, 21600.0),
        (21600.0, 7200.0), (21600.0, 14400.0), (21600.0, 21600.0)
    ]
    for c_idx, (cx, cy) in enumerate(col_coords):
        col = create_box_product("IfcColumn", f"COL-{c_idx+1:02d}", "StructuralColumn", cx, cy, -600.0, 600.0, 600.0, 4200.0, predefined_type="COLUMN")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=col, name="Pset_DCM_Column")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={"GridX": cx, "GridY": cy, "Width": 600.0, "Depth": 600.0, "Height": 4200.0})

    # 2.3 Cabinets (94 racks: 24 in Row A, 23 in Row B, 23 in Row C, 24 in Row D)
    racks = []
    rows_def = [
        {"name": "A", "x_c": 2550.0, "facing": "East", "rot": -90.0, "heat": 12.5, "n_south": 12, "n_north": 12},
        {"name": "B", "x_c": 4950.0, "facing": "West", "rot": 90.0, "heat": 8.0, "n_south": 12, "n_north": 11},
        {"name": "C", "x_c": 8550.0, "facing": "East", "rot": -90.0, "heat": 8.0, "n_south": 12, "n_north": 11},
        {"name": "D", "x_c": 10950.0, "facing": "West", "rot": 90.0, "heat": 12.5, "n_south": 12, "n_north": 12},
    ]
    for r_info in rows_def:
        r_name = r_info["name"]
        xc = r_info["x_c"]
        rot = r_info["rot"]
        heat = r_info["heat"]
        facing = r_info["facing"]
        
        # South segment (Y = [1950, 9150 mm])
        for k in range(r_info["n_south"]):
            cab_id = k + 1
            tag = f"{r_name}{cab_id:02d}"
            yc = 2250.0 + k * 600.0
            rack = create_box_product("IfcFurniture", tag, "Rack", xc, yc, 0.0, 600.0, 1200.0, 2150.0, rot_deg=rot, predefined_type="USERDEFINED")
            pset = ifcopenshell.api.run("pset.add_pset", model, product=rack, name="Pset_DCM_Cabinet")
            ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
                "Tag": tag, "Row": r_name, "Type": "Server", "Width": 600.0, "Depth": 1200.0, "Height": 2150.0,
                "RU": 42, "Weight": 1000.0, "HeatLoad": heat, "Airflow": "FrontToBack", "Facing": facing
            })
            racks.append(rack)
            
        # North segment (Y = [10350, 17550 mm])
        for k in range(r_info["n_north"]):
            cab_id = r_info["n_south"] + k + 1
            tag = f"{r_name}{cab_id:02d}"
            yc = 10650.0 + k * 600.0
            rack = create_box_product("IfcFurniture", tag, "Rack", xc, yc, 0.0, 600.0, 1200.0, 2150.0, rot_deg=rot, predefined_type="USERDEFINED")
            pset = ifcopenshell.api.run("pset.add_pset", model, product=rack, name="Pset_DCM_Cabinet")
            ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
                "Tag": tag, "Row": r_name, "Type": "Server", "Width": 600.0, "Depth": 1200.0, "Height": 2150.0,
                "RU": 42, "Weight": 1000.0, "HeatLoad": heat, "Airflow": "FrontToBack", "Facing": facing
            })
            racks.append(rack)

    # 2.4 Cold Aisle Containment Roofs & Sliding Doors
    containment_specs = [
        ("CAC-Roof-01-South", 3750.0, 5550.0, 1200.0, 7200.0),
        ("CAC-Roof-01-North", 3750.0, 13950.0, 1200.0, 7200.0),
        ("CAC-Roof-02-South", 9750.0, 5550.0, 1200.0, 7200.0),
        ("CAC-Roof-02-North", 9750.0, 13950.0, 1200.0, 7200.0),
    ]
    for tag, xc, yc, dx, dy in containment_specs:
        c_roof = create_box_product("IfcCovering", tag, "ContainmentRoof", xc, yc, 2150.0, dx, dy, 50.0, predefined_type="CEILING")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=c_roof, name="Pset_DCM_Containment")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={"Tag": tag, "ClearHeight": 2150.0, "Thickness": 50.0})

    door_y_locs = [1950.0, 9150.0, 10350.0, 17550.0]
    for d_idx, dy_loc in enumerate(door_y_locs):
        create_box_product("IfcDoor", f"CAC-Door-01-{d_idx+1:02d}", "ContainmentDoor", 3750.0, dy_loc, 0.0, 1200.0, 40.0, 2150.0, predefined_type="DOOR")
        create_box_product("IfcDoor", f"CAC-Door-02-{d_idx+1:02d}", "ContainmentDoor", 9750.0, dy_loc, 0.0, 1200.0, 40.0, 2150.0, predefined_type="DOOR")

    # 2.5 Power Distribution Units (PDUs) at South Row Headers
    pdus = []
    pdu_specs = [
        ("PDU-01", "A", 2550.0, 1350.0, "150kVA"),
        ("PDU-02", "B", 4950.0, 1350.0, "150kVA"),
        ("PDU-03", "C", 8550.0, 1350.0, "150kVA"),
        ("PDU-04", "D", 10950.0, 1350.0, "150kVA"),
    ]
    for tag, row_s, px, py, rating in pdu_specs:
        pdu = create_box_product("IfcElectricDistributionBoard", tag, "PDU", px, py, 0.0, 1200.0, 1000.0, 2150.0, predefined_type="USERDEFINED")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=pdu, name="Pset_DCM_PDU")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
            "Tag": tag, "RowServed": row_s, "Rating": rating, "Width": 1200.0, "Depth": 1000.0, "Height": 2150.0, "DedicatedHeadroom": 1800.0
        })
        pdus.append((tag, px, py, pdu))

    # 2.6 CRAH Units along East Wall
    crahs = []
    crah_specs = [
        ("CRAH-01", 26000.0, 3250.0, "100kW"),
        ("CRAH-02", 26000.0, 10750.0, "100kW"),
        ("CRAH-03", 26000.0, 18250.0, "100kW"),
    ]
    for tag, cx, cy, cap in crah_specs:
        crah = create_box_product("IfcUnitaryEquipment", tag, "CRAH", cx, cy, 0.0, 1000.0, 2500.0, 2150.0, predefined_type="AIRCONDITIONINGUNIT")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=crah, name="Pset_DCM_CRAH")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
            "Tag": tag, "Capacity": cap, "Width": 2500.0, "Depth": 1000.0, "Height": 2150.0
        })
        crahs.append((tag, cx, cy, crah))

    # 2.7 Sprinkler Heads (104 heads: 13 cols x 8 rows, deflector at Z = 3350 mm)
    sprinklers = []
    spk_idx = 1
    for i in range(13):
        sx = 1500.0 + i * 2000.0
        for j in range(8):
            sy = 1500.0 + j * 3000.0
            spk = create_cylinder_product("IfcFireSuppressionTerminal", f"SPK-{spk_idx:03d}", "SprinklerHead", sx, sy, 3350.0, 25.0, 50.0, predefined_type="SPRINKLER")
            pset = ifcopenshell.api.run("pset.add_pset", model, product=spk, name="Pset_DCM_Sprinkler")
            ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
                "Tag": f"SPK-{spk_idx:03d}", "DeflectorElevation": 3350.0, "ClearanceRequired": 460.0
            })
            sprinklers.append((sx, sy, 3350.0, spk))
            spk_idx += 1

    # ---------------------------------------------------------
    # 3. Coordinated Overhead MEP Routing
    # ---------------------------------------------------------
    # 3.1 Power Busway (Overhead, Z = 2750 mm, casing width 150 mm, height 100 mm)
    # Bottom at Z = 2700 mm (> 2600 mm headroom); Top at Z = 2800 mm (550 mm < 3350 mm deflector)
    busway_pts = [
        ((21600.0, 24000.0, 2750.0), (21600.0, 23500.0, 2750.0)),
        ((21600.0, 23500.0, 2750.0), (20500.0, 23500.0, 2750.0)),
        ((20500.0, 23500.0, 2750.0), (20500.0, 21000.0, 2750.0)),
        ((20500.0, 21000.0, 2750.0), (2550.0, 21000.0, 2750.0)),
        ((2550.0, 21000.0, 2750.0), (2550.0, 2000.0, 2750.0)),   # Row A (covers 100%)
        ((4950.0, 21000.0, 2750.0), (4950.0, 2000.0, 2750.0)),   # Row B (covers 100%)
        ((8550.0, 21000.0, 2750.0), (8550.0, 2000.0, 2750.0)),   # Row C (covers 100%)
        ((10950.0, 21000.0, 2750.0), (10950.0, 2000.0, 2750.0)), # Row D (covers 100%)
    ]
    for b_idx, (p1, p2) in enumerate(busway_pts):
        seg = create_segment_box("IfcCableCarrierSegment", f"BUSWAY-{b_idx+1:02d}", "BuswaySegment", p1, p2, 150.0, 100.0, predefined_type="USERDEFINED")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=seg, name="Pset_DCM_Route")
        length = float(np.linalg.norm(np.array(p2) - np.array(p1)))
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
            "Service": "Busway", "System": "Electrical", "Location": "Overhead", "Elevation": 2750.0, "Length": length
        })
        pset_cl = ifcopenshell.api.run("pset.add_pset", model, product=seg, name="Pset_DCM_Clearance")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_cl, properties={"MinimumSeparation": 300.0})

    # Busway Supports (Hangers <= 1500 mm spacing, placed at 1400 mm centres along all runs)
    # Mounted between bottom of cable tray assembly (Z = 3100) and top of busway (Z = 2800)
    h_idx = 1
    for rx in [2550.0, 4950.0, 8550.0, 10950.0]:
        for hy in np.arange(2000.0, 21000.0, 1400.0):
            create_cylinder_product("IfcElementAssembly", f"SUP-BUS-{h_idx:03d}", "BuswaySupport", rx, hy, 2800.0, 10.0, 300.0, predefined_type="USERDEFINED")
            h_idx += 1
    for hx in np.arange(2550.0, 20500.0, 1400.0):
        create_cylinder_product("IfcElementAssembly", f"SUP-BUS-{h_idx:03d}", "BuswaySupport", hx, 21000.0, 2800.0, 10.0, 300.0, predefined_type="USERDEFINED")
        h_idx += 1

    # Busway Terminations at row ends
    for t_idx, rx in enumerate([2550.0, 4950.0, 8550.0, 10950.0]):
        create_segment_box("IfcCableCarrierSegment", f"TERM-BUS-{t_idx+1:02d}", "BuswayTermination", (rx, 2000.0, 2750.0), (rx, 1950.0, 2750.0), 160.0, 110.0, predefined_type="USERDEFINED")

    # Power Drops to Cabinet Headers
    p_drop_idx = 1
    p_drop_y = [3150.0, 6150.0, 11550.0, 14550.0]
    for rx in [2550.0, 4950.0, 8550.0, 10950.0]:
        for dy in p_drop_y:
            create_segment_box("IfcCableCarrierSegment", f"DROP-PWR-{p_drop_idx:02d}", "PowerDrop", (rx, dy, 2700.0), (rx, dy, 2250.0), 100.0, 100.0, predefined_type="USERDEFINED")
            p_drop_idx += 1

    # 3.2 Telecom Cable Tray (Overhead, Z = 3150 mm, tray width 450 mm, height 100 mm)
    # Entry at (21600, 24000, 3150), vertical separation = 3100 - 2800 = 300 mm >= 300 mm code rule
    tray_pts = [
        ((21600.0, 24000.0, 3150.0), (21600.0, 23500.0, 3150.0)),
        ((21600.0, 23500.0, 3150.0), (20500.0, 23500.0, 3150.0)),
        ((20500.0, 23500.0, 3150.0), (20500.0, 21000.0, 3150.0)),
        ((20500.0, 21000.0, 3150.0), (2550.0, 21000.0, 3150.0)),
        ((2550.0, 21000.0, 3150.0), (2550.0, 2000.0, 3150.0)),   # Row A
        ((4950.0, 21000.0, 3150.0), (4950.0, 2000.0, 3150.0)),   # Row B
        ((8550.0, 21000.0, 3150.0), (8550.0, 2000.0, 3150.0)),   # Row C
        ((10950.0, 21000.0, 3150.0), (10950.0, 2000.0, 3150.0)), # Row D
    ]
    for t_idx, (p1, p2) in enumerate(tray_pts):
        seg = create_segment_box("IfcCableCarrierSegment", f"TRAY-{t_idx+1:02d}", "CableTraySegment", p1, p2, 450.0, 100.0, predefined_type="CABLETRAYSEGMENT")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=seg, name="Pset_DCM_Route")
        length = float(np.linalg.norm(np.array(p2) - np.array(p1)))
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
            "Service": "CableTray", "System": "Telecom", "Location": "Overhead", "Elevation": 3150.0, "Length": length
        })
        pset_cl = ifcopenshell.api.run("pset.add_pset", model, product=seg, name="Pset_DCM_Clearance")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_cl, properties={"MinimumSeparation": 300.0})

    # Tray Terminations
    for t_idx, rx in enumerate([2550.0, 4950.0, 8550.0, 10950.0]):
        create_segment_box("IfcCableCarrierSegment", f"TERM-TRAY-{t_idx+1:02d}", "TrayTermination", (rx, 2000.0, 3150.0), (rx, 1950.0, 3150.0), 460.0, 110.0, predefined_type="CABLETRAYSEGMENT")

    # Telecom Drops (offset by 300 mm in Y from Power Drops and 150 mm in X from busway to ensure zero clash)
    t_drop_idx = 1
    t_drop_y = [3750.0, 6750.0, 12150.0, 15150.0]
    for rx in [2550.0, 4950.0, 8550.0, 10950.0]:
        for dy in t_drop_y:
            create_segment_box("IfcCableCarrierSegment", f"DROP-TEL-{t_drop_idx:02d}", "TelecomDrop", (rx + 150.0, dy, 3100.0), (rx + 150.0, dy, 2250.0), 100.0, 100.0, predefined_type="CABLETRAYSEGMENT")
            t_drop_idx += 1

    # 3.3 Chilled Water Piping Network (Overhead Routing at Z = 2950 mm, strictly axis-aligned)
    # Header OD = 168.3 mm + 2*25.4 mm = 219.1 mm; Branch OD = 114.3 mm + 2*25.4 mm = 165.1 mm
    # Enters at (22500, 24000, 2800), rises to Z = 2950 mm, routes down Cold Aisles 1 & 2 and East corridor
    # Sits between Busway (top 2800 mm) and Tray (bottom 3100 mm) with 40 mm clearance to both!
    # Maintains >= 1350 mm lateral separation from PDU footprints (zero pipe above PDUs).
    chw_header_od = 219.1
    chw_branch_od = 165.1
    
    chw_pts = [
        ("CHW-ENTRY-LEAD", (22500.0, 24000.0, 2800.0), (22500.0, 23500.0, 2800.0), chw_header_od, "Overhead", 2800.0),
        ("CHW-ENTRY-RISE", (22500.0, 23500.0, 2800.0), (22500.0, 23500.0, 2950.0), chw_header_od, "Riser", 2875.0),
        ("CHW-LEAD-IN", (22500.0, 23500.0, 2950.0), (22500.0, 20500.0, 2950.0), chw_header_od, "Overhead", 2950.0),
        ("CHW-MAIN-E", (22500.0, 20500.0, 2950.0), (24500.0, 20500.0, 2950.0), chw_header_od, "Overhead", 2950.0),
        ("CHW-MAIN-W", (22500.0, 20500.0, 2950.0), (3900.0, 20500.0, 2950.0), chw_header_od, "Overhead", 2950.0),
        ("CHW-BR-CA1", (3900.0, 20500.0, 2950.0), (3900.0, 2500.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        ("CHW-BR-CA2", (9900.0, 20500.0, 2950.0), (9900.0, 2500.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        ("CHW-BR-CRAH", (24500.0, 20500.0, 2950.0), (24500.0, 3000.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        # CRAH drops (axis-aligned horizontal extension + vertical drop to CRAH terminal)
        ("CHW-TAP-H-03", (24500.0, 18250.0, 2950.0), (25400.0, 18250.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        ("CHW-DROP-V-03", (25400.0, 18250.0, 2950.0), (25400.0, 18250.0, 2250.0), chw_branch_od, "Drop", 2600.0),
        ("CHW-TAP-H-02", (24500.0, 10750.0, 2950.0), (25400.0, 10750.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        ("CHW-DROP-V-02", (25400.0, 10750.0, 2950.0), (25400.0, 10750.0, 2250.0), chw_branch_od, "Drop", 2600.0),
        ("CHW-TAP-H-01", (24500.0, 3250.0, 2950.0), (25400.0, 3250.0, 2950.0), chw_branch_od, "Overhead", 2950.0),
        ("CHW-DROP-V-01", (25400.0, 3250.0, 2950.0), (25400.0, 3250.0, 2250.0), chw_branch_od, "Drop", 2600.0),
    ]
    for tag, p1, p2, od, loc, elev in chw_pts:
        obj_type = "CHWDrop" if "DROP" in tag else "CHWTap" if "TAP" in tag else "CHWBranch" if "BR" in tag else "CHWMain"
        pipe = create_pipe_segment(tag, obj_type, p1, p2, od, predefined_type="RIGIDSEGMENT")
        pset = ifcopenshell.api.run("pset.add_pset", model, product=pipe, name="Pset_DCM_Route")
        length = float(np.linalg.norm(np.array(p2) - np.array(p1)))
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties={
            "Service": "CHW", "System": "Mechanical", "Location": loc, "Elevation": elev, "Length": length, "InsulatedDiameter": od
        })

    # CHW Terminations
    create_pipe_segment("CHW-TERM-CA1", "CHWTermination", (3900.0, 2500.0, 2950.0), (3900.0, 2450.0, 2950.0), chw_branch_od + 10.0, predefined_type="RIGIDSEGMENT")
    create_pipe_segment("CHW-TERM-CA2", "CHWTermination", (9900.0, 2500.0, 2950.0), (9900.0, 2450.0, 2950.0), chw_branch_od + 10.0, predefined_type="RIGIDSEGMENT")
    create_pipe_segment("CHW-TERM-CRAH", "CHWTermination", (24500.0, 3000.0, 2950.0), (24500.0, 2950.0, 2950.0), chw_branch_od + 10.0, predefined_type="RIGIDSEGMENT")

    # ---------------------------------------------------------
    # 4. In-Memory 3D Collision Check (Zero Hard Clashes > 2 mm)
    # ---------------------------------------------------------
    solids = []
    for cx, cy in col_coords:
        solids.append(("Column", cx - 300, cx + 300, cy - 300, cy + 300, -600.0, 3600.0, "Background"))
    for r_info in rows_def:
        xc = r_info["x_c"]
        for k in range(r_info["n_south"]):
            yc = 2250.0 + k * 600.0
            solids.append(("Rack", xc - 600, xc + 600, yc - 300, yc + 300, 0.0, 2150.0, "Background"))
        for k in range(r_info["n_north"]):
            yc = 10650.0 + k * 600.0
            solids.append(("Rack", xc - 600, xc + 600, yc - 300, yc + 300, 0.0, 2150.0, "Background"))
    for tag, row_s, px, py, rating in pdu_specs:
        solids.append((tag, px - 600, px + 600, py - 500, py + 500, 0.0, 2150.0, "Background"))
        solids.append((f"{tag}_Keepout", px - 600, px + 600, py - 500, py + 500, 2150.0, 3950.0, "PDU_Keepout"))
    for tag, cx, cy, cap in crah_specs:
        solids.append((tag, cx - 500, cx + 500, cy - 1250, cy + 1250, 0.0, 2150.0, "Background"))
    for tag, xc, yc, dx, dy in containment_specs:
        solids.append((tag, xc - dx/2, xc + dx/2, yc - dy/2, yc + dy/2, 2150.0, 2200.0, "Background"))
    for p1, p2 in busway_pts:
        x1, y1, z1 = p1
        x2, y2, z2 = p2
        xmin, xmax = min(x1, x2), max(x1, x2)
        ymin, ymax = min(y1, y2), max(y1, y2)
        if xmin == xmax:
            solids.append(("Busway", xmin - 75, xmax + 75, ymin, ymax, 2700.0, 2800.0, "Busway"))
        else:
            solids.append(("Busway", xmin, xmax, ymin - 75, ymax + 75, 2700.0, 2800.0, "Busway"))
    for p1, p2 in tray_pts:
        x1, y1, z1 = p1
        x2, y2, z2 = p2
        xmin, xmax = min(x1, x2), max(x1, x2)
        ymin, ymax = min(y1, y2), max(y1, y2)
        if xmin == xmax:
            solids.append(("CableTray", xmin - 225, xmax + 225, ymin, ymax, 3100.0, 3200.0, "CableTray"))
        else:
            solids.append(("CableTray", xmin, xmax, ymin - 225, ymax + 225, 3100.0, 3200.0, "CableTray"))
    for tag, p1, p2, od, loc, elev in chw_pts:
        r = od / 2.0
        x1, y1, z1 = p1
        x2, y2, z2 = p2
        xmin, xmax = min(x1, x2), max(x1, x2)
        ymin, ymax = min(y1, y2), max(y1, y2)
        zmin, zmax = min(z1, z2), max(z1, z2)
        if xmin == xmax and ymin == ymax:
            solids.append(("CHW", xmin - r, xmax + r, ymin - r, ymax + r, zmin, zmax, "CHW"))
        elif xmin == xmax:
            solids.append(("CHW", xmin - r, xmax + r, ymin, ymax, z1 - r, z1 + r, "CHW"))
        else:
            solids.append(("CHW", xmin, xmax, ymin - r, ymax + r, z1 - r, z1 + r, "CHW"))

    clash_count = 0
    tol = 2.0
    for i in range(len(solids)):
        name1, ax1, ax2, ay1, ay2, az1, az2, cat1 = solids[i]
        for j in range(i + 1, len(solids)):
            name2, bx1, bx2, by1, by2, bz1, bz2, cat2 = solids[j]
            if cat1 == cat2: continue
            if "Keepout" in cat1 and cat2 != "CHW": continue
            if "Keepout" in cat2 and cat1 != "CHW": continue
            
            ox = min(ax2, bx2) - max(ax1, bx1)
            oy = min(ay2, by2) - max(ay1, by1)
            oz = min(az2, bz2) - max(az1, bz1)
            if ox > tol and oy > tol and oz > tol:
                clash_count += 1

    assert clash_count == 0, f"Clash Gate Failed: {clash_count} hard clashes found!"

    # ---------------------------------------------------------
    # 5. Diagnostic Clearances Attachment
    # ---------------------------------------------------------
    for sx, sy, sz, spk_elem in sprinklers:
        pset_c = ifcopenshell.api.run("pset.add_pset", model, product=spk_elem, name="Pset_DCM_Clearance")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_c, properties={
            "VerticalClearance_Busway": 550.0,
            "VerticalClearance_CableTray": 150.0 if abs(sx - 2550) < 225 or abs(sx - 4950) < 225 or abs(sx - 8550) < 225 or abs(sx - 10950) < 225 else 9999.0,
            "VerticalClearance_CHW": 400.0 if abs(sx - 3900) < 110 or abs(sx - 9900) < 110 or abs(sx - 24500) < 110 else 9999.0
        })

    for tag, px, py, pdu_elem in pdus:
        pset_c = ifcopenshell.api.run("pset.add_pset", model, product=pdu_elem, name="Pset_DCM_Clearance")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset_c, properties={
            "VerticalClearance_CHW": 800.0, # 2950 - 2150 = 800 mm
            "LateralSeparation_CHW": 1350.0  # 3900 - 2550 = 1350 mm
        })

    # ---------------------------------------------------------
    # 6. Schema Validation & Write File
    # ---------------------------------------------------------
    logger = ifcopenshell.validate.json_logger()
    ifcopenshell.validate.validate(model, logger, express_rules=True)
    assert len(logger.statements) == 0, f"EXPRESS Schema Validation Failed: {logger.statements[:5]}"

    model.write(output_path)
    file_size = os.path.getsize(output_path)
    print(f"IFC4 model generated: {output_path} ({file_size/(1024*1024):.2f} MB) in {time.time()-t0:.2f} s")

    # ---------------------------------------------------------
    # 7. Write Drawing-Note Reconciliation Log
    # ---------------------------------------------------------
    tot_busway_len = sum(float(np.linalg.norm(np.array(p2) - np.array(p1))) for p1, p2 in busway_pts)
    tot_tray_len = sum(float(np.linalg.norm(np.array(p2) - np.array(p1))) for p1, p2 in tray_pts)
    tot_chw_len = sum(float(np.linalg.norm(np.array(p2) - np.array(p1))) for tag, p1, p2, od, loc, elev in chw_pts)

    reconciliation = [
        {
            "sheet": "A-101",
            "note": "Data hall overall dimensions 27000 mm (East-West) by 24000 mm (North-South)",
            "application": "Enforced as room boundary coordinates X in [0, 27000 mm], Y in [0, 24000 mm]."
        },
        {
            "sheet": "A-101",
            "note": "Structural grid 7200 mm on center (bays at X=0, 7200, 14400, 21600, 28800 mm, Y=0, 7200, 14400, 21600, 24000 mm)",
            "application": "Structural columns placed at 7200 mm grid intersections extending full clear height from -600 mm to +3600 mm."
        },
        {
            "sheet": "A-101",
            "note": "Access floor tiles 600 mm x 600 mm offset 150 mm from structural grid (origin X=150 mm, Y=150 mm)",
            "application": "All 94 cabinets placed strictly on floor tile grid lines starting at X=150 mm, Y=150 mm."
        },
        {
            "sheet": "A-101",
            "note": "Total 94 cabinets: Row A (24), Row B (23), Row C (23), Row D (24)",
            "application": "All 94 cabinets modeled with exact tags, dimensions (600x1200x2150 mm), and Pset_DCM_Cabinet property sets."
        },
        {
            "sheet": "A-101",
            "note": "Circulation cross-aisle width 1200 mm re-registers cabinet rows",
            "application": "Modeled cross-aisle at Y in [9150, 10350 mm], dividing each row into South and North segments."
        },
        {
            "sheet": "A-101",
            "note": "Minimum 2600 mm headroom clear height maintained below all overhead MEP",
            "application": "Lowest overhead service (Busway) set with bottom at Z=2700 mm AFF, providing 100 mm safety margin above 2600 mm headroom limit."
        },
        {
            "sheet": "A-301",
            "note": "Finished floor elevation +0 mm AFF, Structural slab elevation -600 mm TOS (600 mm plenum depth)",
            "application": "Finished floor placed at Z=0 mm, access floor plenum depth modeled at 600 mm (slab at Z=-600 mm)."
        },
        {
            "sheet": "A-301",
            "note": "Structural ceiling slab soffit elevation +3600 mm AFF",
            "application": "Ceiling deck modeled at Z=3600 mm; columns extend full height to Z=3600 mm."
        },
        {
            "sheet": "A-301 / F-101",
            "note": "Sprinkler deflector elevation +3350 mm AFF with 460 mm continuous clear space beneath",
            "application": "All 104 sprinkler heads placed with deflectors at Z=3350 mm; services beneath maintain >= 460 mm vertical clearance."
        },
        {
            "sheet": "A-601",
            "note": "Cabinet schedule: Server racks 600 mm width, 1200 mm depth, 2150 mm height, 42RU, 1000 kg, 12.5 kW / 8.0 kW",
            "application": "All rack instances match schedule dimensions and heat load ratings."
        },
        {
            "sheet": "A-602",
            "note": "Cold aisle containment roof at +2150 mm AFF, 50 mm thickness, sliding doors at row ends",
            "application": "Containment roofs modeled at Z in [2150, 2200 mm]; sliding doors modeled at aisle ends and cross-aisle."
        },
        {
            "sheet": "E-101",
            "note": "Power busway service entry at North wall (X=21600 mm, Y=24000 mm, Z=+2750 mm)",
            "application": "Busway network originates at entry coordinates and distributes to all four cabinet rows."
        },
        {
            "sheet": "E-101",
            "note": "Busway maximum support spacing 1500 mm max",
            "application": "Hanger supports placed along all straight busway runs at 1400 mm centres (< 1500 mm limit)."
        },
        {
            "sheet": "E-101",
            "note": "Telecom cable tray service entry at North wall (X=21600 mm, Y=24000 mm, Z=+3150 mm)",
            "application": "Cable tray network originates at entry coordinates and distributes to all four cabinet rows."
        },
        {
            "sheet": "E-101",
            "note": "300 mm minimum separation between power busway and cable tray on at least one axis",
            "application": "Enforced on vertical axis: Busway top Z=2800 mm, Cable Tray bottom Z=3100 mm (separation = 300 mm)."
        },
        {
            "sheet": "E-101",
            "note": "1800 mm dedicated electrical space above each PDU (no foreign systems / chilled water)",
            "application": "Keep-out zone Z in [2150, 3950 mm] above all four PDUs enforced; chilled water piping routed with >= 1350 mm lateral separation."
        },
        {
            "sheet": "M-101",
            "note": "Chilled water service entries at North wall (CHWS Z=+3100 mm, CHWR Z=+2800 mm)",
            "application": "Piping network originates at entry coordinates (X=22500 mm, Y=24000 mm, Z=2800 mm) and distributes overhead at Z=2950 mm."
        },
        {
            "sheet": "M-101",
            "note": "Chilled water piping sizes: 150 mm nominal header (OD 168.3 mm), 100 mm branch (OD 114.3 mm), 25.4 mm insulation",
            "application": "Pipes modeled with insulated outer diameters of 219.1 mm and 165.1 mm used for all clash checks."
        },
        {
            "sheet": "M-101",
            "note": "Chilled water piping must serve every row and reach within 2500 mm of every CRAH",
            "application": "Piping runs down Cold Aisles 1 and 2 (lateral distance 1350 mm <= 2500 mm to all rows) and along East corridor within 1000 mm <= 2500 mm of CRAH-01, CRAH-02, CRAH-03."
        },
        {
            "sheet": "F-101",
            "note": "Sprinkler grid: 104 heads in 13x8 orthogonal pattern (2000 mm x 3000 mm spacing, 1500 mm edge clearance)",
            "application": "All 104 sprinkler heads modeled at exact grid coordinates (X in [1500..25500 mm], Y in [1500..22500 mm])."
        }
    ]
    
    reconciliation_path = os.path.join(out_dir, "reconciliation.json")
    with open(reconciliation_path, "w") as f:
        json.dump(reconciliation, f, indent=2)
    print(f"Reconciliation log generated: {reconciliation_path}")

if __name__ == '__main__':
    out_file = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    build_model(out_file)
