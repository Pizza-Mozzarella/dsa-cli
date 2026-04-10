import sys
# dont need os
from problem import create_problem
from run import run_problem
# from stress import stress_test   # future

def main():
    if len(sys.argv) < 3:
        print("Usage: pmcp <command> <mode> [args...]")
        return

    cmd  = sys.argv[1]   # new / stress
    mode = sys.argv[2]   # arr / graph
    args = sys.argv[3:]  # phần còn lại

    # ===== dispatch =====
    if cmd == "new":
        create_problem(mode, args)

    elif cmd == "run":
        run_problem(mode, args)
        
    # elif cmd == "stress":
    #     stress_test(mode, args)

    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()