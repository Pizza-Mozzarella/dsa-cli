import os
import shutil
import subprocess

# root project (dsa-cli)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def create_problem(mode, args):
    if len(args) < 1:
        print("Usage: pmcp new <mode> <name>")
        return

    name = args[0]
    base = os.path.join(BASE_DIR, "problems", mode, name)

    # ===== create folders =====
    os.makedirs(os.path.join(base, "src"), exist_ok=True)
    os.makedirs(os.path.join(base, "bin"), exist_ok=True)
    os.makedirs(os.path.join(base, "tmp"), exist_ok=True)
    os.makedirs(os.path.join(base, "fails"), exist_ok=True)
    os.makedirs(os.path.join(base, "tests"), exist_ok=True)

    # ===== create run files (safe) =====
    in_path = os.path.join(base, "in-run.txt")
    out_path = os.path.join(base, "out-run.txt")
    solution_path = os.path.join(base, "solution.md")

    if not os.path.exists(in_path):
        open(in_path, "w").close()

    if not os.path.exists(out_path):
        open(out_path, "w").close()

    if not os.path.exists(solution_path):
        open(solution_path, "w").close()

    # ===== copy templates (safe) =====
    template_dir = os.path.join(BASE_DIR, "templates")
    files = ["main.cpp", "brute.cpp", "gen.cpp", "checker.cpp"]

    for f in files:
        src = os.path.join(template_dir, f)
        dst = os.path.join(base, "src", f)

        if not os.path.exists(src):
            print(f"❌ Missing template: {src}")
            return

        if os.path.exists(dst):
            print(f"[SKIP] {dst}")
        else:
            print(f"[COPY] {src} -> {dst}")
            shutil.copy(src, dst)

    print(f"✅ Created {base}")

    # ===== open main.cpp =====
    main_file = os.path.join(base, "src", "main.cpp")
    subprocess.run(["code", main_file])