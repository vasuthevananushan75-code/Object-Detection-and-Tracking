
import cv2
import time
from ultralytics import YOLO
from collections import Counter

# ==========================================
# 1. LOAD YOLO MODEL
# ==========================================

print("Loading YOLO Model...")

model = YOLO("yolo11n.pt")

print("Model Loaded Successfully!")

# ==========================================
# 2. SELECT VIDEO SOURCE
# ==========================================

print("\nSELECT VIDEO SOURCE")
print("1. Webcam")
print("2. Video File")

choice = input("Enter choice: ").strip()

if choice == "1":
    cap = cv2.VideoCapture(0)

elif choice == "2":
    video_path = input("Enter video path: ").strip().strip('"')
    cap = cv2.VideoCapture(video_path)

else:
    print("Invalid Choice!")
    exit()

if not cap.isOpened():
    print("Cannot Open Video Source!")
    exit()

# ==========================================
# 3. VIDEO SETTINGS
# ==========================================

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

source_fps = cap.get(cv2.CAP_PROP_FPS)

if source_fps <= 0:
    source_fps = 30

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    "output_tracking.mp4",
    fourcc,
    source_fps,
    (width, height)
)

if not writer.isOpened():
    print("Cannot Create Output Video!")
    cap.release()
    exit()

# ==========================================
# 4. TRACKING VARIABLES
# ==========================================

previous_time = time.time()

unique_ids = set()

total_frames = 0

print("\nObject Tracking Started!")

# ==========================================
# 5. MAIN LOOP
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    total_frames += 1

    # Calculate FPS
    current_time = time.time()

    fps = 1 / max(current_time - previous_time, 0.000001)

    previous_time = current_time

    # ======================================
    # YOLO OBJECT DETECTION AND TRACKING
    # ======================================

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.4,
        imgsz=640,
        verbose=False
    )

    result = results[0]

    output = result.plot(
        line_width=2,
        labels=True,
        conf=True
    )

    # ======================================
    # OBJECT COUNTING
    # ======================================

    object_counts = Counter()

    if result.boxes is not None:

        classes = result.boxes.cls.cpu().numpy()

        for class_id in classes:

            class_name = model.names[int(class_id)]

            object_counts[class_name] += 1

        # Collect unique tracking IDs
        if result.boxes.id is not None:

            ids = result.boxes.id.cpu().numpy().astype(int)

            for track_id in ids:
                unique_ids.add(track_id)

    total_objects = sum(object_counts.values())

    # ======================================
    # PROFESSIONAL DASHBOARD
    # ======================================

    panel_width = min(310, width)

    cv2.rectangle(
        output,
        (0, 0),
        (panel_width, 165),
        (30, 30, 30),
        -1
    )

    cv2.putText(
        output,
        "OBJECT TRACKING SYSTEM",
        (10, 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (0, 255, 255),
        2
    )

    cv2.putText(
        output,
        f"FPS: {fps:.1f}",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.putText(
        output,
        f"Objects: {total_objects}",
        (10, 95),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.putText(
        output,
        f"Unique IDs: {len(unique_ids)}",
        (10, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.putText(
        output,
        f"Frames: {total_frames}",
        (10, 155),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    # ======================================
    # SAVE PROCESSED VIDEO
    # ======================================

    writer.write(output)

    # ======================================
    # DISPLAY OUTPUT
    # ======================================

    cv2.imshow(
        "Professional Object Detection System",
        output
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ==========================================
# 6. RELEASE RESOURCES
# ==========================================

cap.release()
writer.release()

cv2.destroyAllWindows()

print("\n================================")
print("OBJECT TRACKING COMPLETED")
print("Total Frames:", total_frames)
print("Unique Tracking IDs:", len(unique_ids))
print("Saved: output_tracking.mp4")
print("================================")
