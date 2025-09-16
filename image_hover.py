from PIL import Image, ImageTk

# Constants
ZOOM_STEPS = 10
ZOOM_DELAY = 20  

# Global variables to store image references
zooming = False
hovering = False

# Hover in
def on_enter(event):
    global hovering
    hovering = True
    animate_zoom(zoom_in=True, image_label=event.widget)

# Hover out
def on_leave(event):
    global hovering
    hovering = False
    animate_zoom(zoom_in=False, image_label=event.widget)

# Animation logic
def animate_zoom(zoom_in, image_label):
    global zooming

    if zooming:
        return
    zooming = True
    step_count = ZOOM_STEPS

    def step(current_step):
        nonlocal zoom_in
        global zooming

        # Cancel if hover status changed
        if zoom_in and not hovering:
            zooming = False
            animate_zoom(False, image_label)
            return
        elif not zoom_in and hovering:
            zooming = False
            animate_zoom(True, image_label)
            return

        # Exit condition
        if current_step > step_count:
            zooming = False
            return

        factor = current_step / step_count if zoom_in else (step_count - current_step) / step_count
        new_width = int(image_label.small_size[0] + factor * (image_label.full_size[0] - image_label.small_size[0]))
        new_height = int(image_label.small_size[1] + factor * (image_label.full_size[1] - image_label.small_size[1]))

        resized = image_label.original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        frame = ImageTk.PhotoImage(resized)
        image_label.config(image=frame)
        image_label.image = frame

        image_label.after(ZOOM_DELAY, lambda: step(current_step + 1))

    step(0)
