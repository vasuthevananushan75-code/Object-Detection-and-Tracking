# System Flowchart

```mermaid
flowchart TD
A([Start]) --> B[Load YOLO Model]
B --> C[Select Video Source]
C --> D[Read Video Frame]
D --> E[Detect Objects]
E --> F[Track Objects]
F --> G[Draw Bounding Boxes]
G --> H[Display Results]
H --> I{Video Finished or Q?}
I -->|No| D
I -->|Yes| J[Save Output]
J --> K([End])
```
