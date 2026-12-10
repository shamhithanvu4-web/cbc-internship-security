
# Day 1: Linux, Users and Permissions

What I built: Created secret.txt and shared.txt using a Bash script.

What it printed: Displayed file permissions in symbolic and numeric formats.

What I learned: chmod changes file permissions. 777 is dangerous because it gives everyone read, write and execute permissions.

![output](output.png)


---
<details><summary>Today's steps (the same as in your classroom)</summary>

## Learn
- ls -l shows who can read (r), write (w) and run (x)
- 600 = only me; 644 = me write, everyone read; 777 = everyone everything (dangerous)
- chmod changes permissions, chown changes the owner

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-security` then `git pull`. Windows: use Ubuntu (WSL); install it once with `wsl --install` in PowerShell (Run as administrator). Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-security.git` (first time only), then `%cd cbc-internship-security` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-security` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/permissions.sh`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/permissions.sh`. Colab: start a new cell with the line `%%writefile day-01/permissions.sh`, paste the script under it and run the cell.
5. Run it from the repo folder: `bash day-01/permissions.sh`. Colab: `!bash day-01/permissions.sh`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4).
7. Try chmod 777 on a test file and explain in README why that is dangerous.
8. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output.png` and add the line `![output](output.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 1: Linux, users and permissions"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-security/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-security` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Create a private secret.txt (600) and a readable shared.txt (644), show ls -l and the number form, and explain why 777 is dangerous.

## Run
```
bash day-01/permissions.sh
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
