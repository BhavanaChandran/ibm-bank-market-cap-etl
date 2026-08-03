from datetime import datetime
def log_progress(message):
    date = str(datetime.now())
    with open("code_log.txt", "a") as logfile:
        logfile.write(f"{date} {message}\n")
log_progress("Test entry")