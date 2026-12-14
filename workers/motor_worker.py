def motor_worker(motor_queue):
    while True:
        motor_command = motor_queue.get()
        if motor_command is None:
            break
        # Process the motor command here
        print(f"Processing motor command: {motor_command}")