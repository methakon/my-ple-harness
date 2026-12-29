import openpyxl

# 1. Frontage and Tree Verification
# Windmill Ln: 2,560 lf
# Interior Collector: 1,180 lf
# Rainbow Blvd: 420 lf
frontages = {
    'Windmill Ln. (south frontage)': 2560,
    'Interior Collector (both sides)': 1180,
    'Rainbow Blvd. (entry frontage)': 420
}
trees_shown = {
    'Windmill Ln. (south frontage)': 34,
    'Interior Collector (both sides)': 16,
    'Rainbow Blvd. (entry frontage)': 8
}

total_frontage = sum(frontages.values())
trees_required = {k: int(v / 20) for k, v in frontages.items()}
total_trees_req = sum(trees_required.values())
total_trees_shown = sum(trees_shown.values())
tree_deficit = total_trees_req - total_trees_shown

print(f"Total Frontage: {total_frontage} lf")
print(f"Total Trees Required: {total_trees_req}")
print(f"Total Trees Shown: {total_trees_shown}")
print(f"Tree Deficit: {tree_deficit} trees")

for k in frontages:
    print(f"  {k}: {frontages[k]} lf -> Req: {trees_required[k]}, Shown: {trees_shown[k]}, Deficit: {trees_required[k] - trees_shown[k]}")

# 2. Water Demand Calculations
gal_per_acft = 325851
sqft_per_acre = 43560

# Baseline
baseline_trees = 74 # 58 street + 6 entry + 10 park
baseline_tree_gal = baseline_trees * 2000
baseline_tree_acft = baseline_tree_gal / gal_per_acft

turf_sf = 18400
turf_rate = 5.5 # ft/yr
turf_cuft = turf_sf * turf_rate
turf_acft = turf_cuft / sqft_per_acre

drip_sf = 22200
drip_rate = 1.0 # ft/yr
drip_cuft = drip_sf * drip_rate
drip_acft = drip_cuft / sqft_per_acre

baseline_total_acft = turf_acft + drip_acft + baseline_tree_acft

print("\n--- Baseline Water Demand ---")
print(f"Turf: {turf_sf} sf @ 5.5 ft/yr = {turf_cuft} cu ft = {turf_acft:.2f} ac-ft/yr")
print(f"Drip: {drip_sf} sf @ 1.0 ft/yr = {drip_cuft} cu ft = {drip_acft:.2f} ac-ft/yr")
print(f"Trees: {baseline_trees} trees @ 2,000 gal/yr = {baseline_tree_gal} gal = {baseline_tree_acft:.2f} ac-ft/yr")
print(f"Total Baseline: {baseline_total_acft:.2f} ac-ft/yr")

# Revised with L-4 (208 street trees + 6 entry + 10 park = 224 trees)
revised_trees = 224
revised_tree_gal = revised_trees * 2000
revised_tree_acft = revised_tree_gal / gal_per_acft
revised_total_acft = turf_acft + drip_acft + revised_tree_acft
tree_increase_gal = (revised_trees - baseline_trees) * 2000
tree_increase_acft = tree_increase_gal / gal_per_acft

print("\n--- Revised Water Demand (with L-4, 208 street trees) ---")
print(f"Revised Trees: {revised_trees} trees @ 2,000 gal/yr = {revised_tree_gal} gal = {revised_tree_acft:.2f} ac-ft/yr")
print(f"Tree Demand Increase: +{tree_increase_gal} gal/yr = +{tree_increase_acft:.2f} ac-ft/yr")
print(f"Total Revised Demand: {revised_total_acft:.2f} ac-ft/yr (Increase of {((revised_total_acft/baseline_total_acft)-1)*100:.1f}%)")

# Converted Turf Scenario
converted_park_drip_sf = 18400
converted_park_drip_cuft = converted_park_drip_sf * 1.0
converted_park_drip_acft = converted_park_drip_cuft / sqft_per_acre
turf_savings_acft = turf_acft - converted_park_drip_acft

converted_total_acft = converted_park_drip_acft + drip_acft + revised_tree_acft

print("\n--- Converted Turf Scenario ---")
print(f"Converted Park Drip: {converted_park_drip_sf} sf @ 1.0 ft/yr = {converted_park_drip_acft:.2f} ac-ft/yr")
print(f"Turf Savings: {turf_savings_acft:.2f} ac-ft/yr")
print(f"Total Converted Demand: {converted_total_acft:.2f} ac-ft/yr (Net change from baseline: {converted_total_acft - baseline_total_acft:.2f} ac-ft/yr, or {((converted_total_acft/baseline_total_acft)-1)*100:.1f}%)")

