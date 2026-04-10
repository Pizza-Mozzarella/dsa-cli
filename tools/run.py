import os
import subprocess
import sys

BASE = "problems"


def compile_if_needed(src, out):
    if (not os.path.exists(out) or
        os.path.getmtime(src) > os.path.getmtime(out)):

        print(f"[BUILD] {src}")
        res = subprocess.run(["g++", src, "-O2", "-std=c++17", "-o", out])
        if res.returncode != 0:
            print("[ERROR] Compile failed")
            sys.exit(1)




def run_exec(exe, inp, out):
    with open(inp, "r") as fin, open(out, "w") as fout:
        res = subprocess.run([exe], stdin=fin, stdout=fout)
        if res.returncode != 0:
            print("[ERROR] Runtime error")
            sys.exit(1)


def compare(a, b):
    return open(a).read().strip() == open(b).read().strip()


def run_problem(ptype, args):
    if len(args) < 2:
        print("Usage: pmcp run <type> <problem> <solution>")
        return

    pname = args[0]
    sol   = args[1]

    base = os.path.join(BASE, ptype, pname)
    src  = os.path.join(base, "src")
    bin  = os.path.join(base, "bin")
    tmp  = os.path.join(base, "tmp")

    os.makedirs(bin, exist_ok=True)
    os.makedirs(tmp, exist_ok=True)

    in_file  = os.path.join(base, "in-run.txt")
    out_file = os.path.join(base, "out-run.txt")
    ans_file = os.path.join(tmp, "ans.txt")


    sol_src = os.path.join(src, f"{sol}.cpp")
    sol_bin = os.path.join(bin, sol)

    brute_src = os.path.join(src, "brute.cpp")
    brute_bin = os.path.join(bin, "brute")

    if not os.path.exists(sol_src):
        print("[ERROR] Solution not found")
        return

    if not os.path.exists(in_file):
        print("[ERROR] in-run.txt not found")
        return

    # compile main
    compile_if_needed(sol_src, sol_bin)

    # run main
    run_exec(sol_bin, in_file, out_file)

    # check brute nếu có
    if os.path.exists(brute_src):
        compile_if_needed(brute_src, brute_bin)
        run_exec(brute_bin, in_file, ans_file)

        if compare(out_file, ans_file):
            print("[OK] AC")
        else:
            print("[FAIL] WA\n")

            print("Input:")
            print(open(in_file).read())

            print("Expected:")
            print(open(ans_file).read())

            print("Got:")
            print(open(out_file).read())
    else:
        print("[DONE] Ran without brute")