# GeoPulse – Day 5 Summary

## Objective
Build dbt mart models to analyze unique devices, store visits, multi-store
visitors, and store-pair overlap for retail cannibalization analysis.

## Models Created

1. dim_device
   - Stores unique device-level information.
   - Includes total GPS pings, first and last seen timestamps,
     and distinct observed locations.

2. dim_store
   - Loads and validates store location information.
   - Uses store coordinates and geofence radius.

3. fct_device_store_visits
   - Maps GPS records to store geofences.
   - Aggregates device activity by store and date.

4. mart_multi_store_devices
   - Classifies devices based on the number of stores visited.

5. mart_cannibalization_summary
   - Calculates total unique devices, single-store devices,
     multi-store devices, unclassified devices, and percentages.

6. mart_store_pair_overlap
   - Calculates shared visitors between store pairs.
   - Uses Jaccard similarity to measure visitor overlap.

## Validation

- All 6 dbt mart models executed successfully.
- All 4 existing staging data tests passed.
- No dbt model or test errors.

## Data Limitation

The store_locations.csv file currently contains only column headers
and no verified store records.

Therefore, store-level visit mapping and store-pair overlap
cannot yet produce meaningful results.

Devices without verified store geofence matches remain unclassified.
This does not mean that no customers visit the stores.

## Jaccard Similarity

Jaccard similarity is calculated as:

Shared visitors / (Store A visitors + Store B visitors - Shared visitors)

It measures visitor overlap between two stores. It does not
independently prove sales cannibalization.

Sales or revenue data is required to validate commercial impact.

## Day 5 Outcome

Completed the six dbt mart models and successfully validated
the existing staging data tests.