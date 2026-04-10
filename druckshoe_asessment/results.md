Task 2 Results

Bounding Box

Min X: -128.42 mm
Max X: 131.67 mm

Min Y: -47.85 mm
Max Y: 49.92 mm

Min Z: -2.14 mm
Max Z: 56.83 mm

Model Height: 58.97 mm

Layer Height: 0.2 mm

Layer Count: 294 layers



Task 3 Results

Formula:
Total Print Time = Sum of Layer Perimeters / Print Speed

Print Speed: 60 mm/s
Layer Count: 294

Estimated Print Time:
58.47 minutes



Task 4

Files Referenced:

PrintConfig.cpp
PrintObject.cpp
Slicing.cpp
Layer.cpp


User sets layer height in UI

↓
PrintConfig.cpp loads layer_height

↓
PrintObject.cpp accesses layer_height

↓
Slicing.cpp generates layers

↓
Layer.cpp assigns Z positions





