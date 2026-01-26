import psutil
import time

def main():
    procs = []
    for pid in psutil.pids():
        try:
            p = psutil.Process(pid)
            p.cpu_percent(None) 
            procs.append(p)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    time.sleep(1)

    rows = []
    for p in procs:
        try:
            cpu = p.cpu_percent(None)
            rows.append((cpu, p.pid, p.name(), p.status(), p.num_threads()))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    for cpu, pid, name, status, threads in sorted(rows, reverse=True):
        print(f"ID:{pid} | {name} | STATUS:{status} | CPU:{cpu:.1f}% | THREADS:{threads}")

if __name__ == "__main__":
    main()
