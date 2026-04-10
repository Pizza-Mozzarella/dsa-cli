# dsa-cli (English)

A minimal CLI tool for practicing Data Structures and Algorithms using C++.

## Overview

This tool is designed for fast and simple DSA practice:

- Create new problems quickly
- Run solutions with a single input file
- Compare results with a brute-force solution

---

## Usage

### Create a new problem
```bash
pmcp new <type> <problem>
```
### Run a solution
```bash
pmcp run <type> <problem> <file>
```
---

## Workflow

code → edit in-run.txt → pmcp run → repeat

---

## Project Structure
```bash
problems/
└── <type>/
    └── <problem>/
        ├── src/
        ├── bin/
        ├── in-run.txt
        ├── out-run.txt
        ├── tmp/
        ├── fails/
        ├── tests/
        └── solution.md
```
---

## Notes

- in-run.txt: input file
- out-run.txt: output file
- tmp/: temporary files
- fails/: failing test cases
- solution.md: notes and ideas

---

## Goal

Keep the tool simple, fast, and focused on solving problems.


#

# dsa-cli (Vietnamese)

CLI tool phục vụ việc luyện tập DSA cá nhân bằng C++.

## Tổng quan

Công cụ CLI cơ bản với 2 chức năng chính:

- Tạo nhanh cấu trúc problem
- Chạy code với 1 input và so sánh với brute-force solution

> Chưa hỗ trợ debug hoặc stress test

---

## Cách dùng

### Tạo problem
```bash
pmcp new <type> <problem>
```
Cấu trúc:
```bash
problems/<type>/<problem>/
    bin/
    fails/
    src/
        brute.cpp
        checker.cpp
        gen.cpp
        main.cpp
    tests/
    tmp/
    in-run.txt
    out-run.txt
    solution.md
```
---

### Chạy solution
```bash
pmcp run <type> <problem> <file>
```
- main đọc từ `in-run.txt`
- main ghi vào `out-run.txt`
- brute ghi vào `tmp/ans.txt`

---

## Workflow

pmcp new → code → edit in-run.txt → pmcp run → repeat

---

## Ghi chú

- in-run.txt: input
- out-run.txt: output
- tmp/: file tạm
- fails/: test fail (dùng cho stress sau này)
- solution.md: ghi lại cách giải



===



