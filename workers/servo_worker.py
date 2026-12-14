def servo_worker(servo_queue):
    while True:
        servo_command = servo_queue.get()
        if servo_command is None:
            break
        # Process the servo command here
        print(f"Processing servo command: {servo_command}")