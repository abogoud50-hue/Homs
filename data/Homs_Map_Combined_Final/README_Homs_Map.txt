Homs_Map_Combined
=================

Contents
--------
- Homs_Map_Combined.geojson: merged GeoJSON FeatureCollection.
- The merged file combines the previously supplied Homs OSM export with the
  additional 75-feature land-use export supplied in this conversation.

Requested bounding box
----------------------
South: 34.690000
West:  36.660000
North: 34.770000
East:  36.780000

Coordinate reference
--------------------
Coordinates are retained as supplied in GeoJSON longitude/latitude order
(WGS84 / EPSG:4326; CRS84).

Feature count
-------------
Merged features: 2356
Duplicate OSM IDs skipped: 0
Geometry types: {'MultiLineString': 1, 'Polygon': 192, 'LineString': 2059, 'Point': 104}

OSM tag counts (features carrying each tag)
-------------------------------------------
{'waterway': 9, 'natural': 7, 'historic': 14, 'tourism': 52, 'leisure': 118, 'place': 35, 'highway': 1133, 'building': 918, 'landuse': 75}

Important interpretation
------------------------
- highway: 1133 features tagged as roads/highways.
- landuse: 75 land-use features from the added export.
- building: 918 features carry a building tag in the
  earlier combined source. However, inspect their geometry before treating them
  as building footprints: the earlier source represented these tagged features
  as LineString geometries, not Polygon footprints. They are therefore NOT
  verified building-area polygons.
- The added 75-feature file contains land-use polygons (residential,
  commercial, and industrial categories), not individual building footprints.
- OSM completeness and positional accuracy vary by area. Absence from this
  export does not mean a feature is absent on the ground.

Sources and licensing
---------------------
Source: OpenStreetMap contributors, accessed through Overpass Turbo exports
and the user-provided GitHub Actions artifact.
Attribution: © OpenStreetMap contributors
Licence: Open Database License (ODbL) 1.0
https://www.openstreetmap.org/copyright
https://opendatacommons.org/licenses/odbl/1-0/

No features were invented. Original feature geometries and coordinates were
preserved; duplicate OSM IDs, where identifiable, were not repeated.
