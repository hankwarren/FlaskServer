def ranger_worker(ranger_queue):
    while True:
        ranger_command = ranger_queue.get()
        if ranger_command is None:
            break
        # Process the ranger command here
        # Once I get a distance return it to the main process
        print(f"Processing ranger command: {ranger_command}")