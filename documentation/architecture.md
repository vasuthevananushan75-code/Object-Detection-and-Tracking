# System Architecture

```mermaid
flowchart TD
A[Video Input] --> B[OpenCV]
B --> C[Frame Processing]
C --> D[YOLO11n Detection]
D --> E[ByteTrack Tracking]
E --> F[Tracking IDs]
F --> G[Bounding Boxes]
G --> H[Object Count and FPS]
H --> I[Display Output]
I --> J[Save Video]
```
