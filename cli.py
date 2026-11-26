import sys
import tasks


def main():
    if len(sys.argv) < 2:
        print("Usage: python cli.py [add|list|done] ...")
        return
    cmd = sys.argv[1]
    if cmd == "add":
        tasks.add_task(" ".join(sys.argv[2:]))
        print("Task added")
    elif cmd == "list":
        for t in tasks.list_tasks():
            mark = "x" if t["done"] else " "
            print(f"[{mark}] {t['id']}. {t['title']}")
    elif cmd == "done":
        tasks.complete_task(int(sys.argv[2]))
        print("Task completed")
    else:
        print("Unknown command")


if __name__ == "__main__":
    main()