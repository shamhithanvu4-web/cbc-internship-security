
# Day 1: Linux, Users and Permissions

What I built: Created a Bash script to generate secret.txt and shared.txt with different file permissions.

What it printed: Displayed file permissions using ls -l and numeric formats using stat.

What I learned: chmod changes file permissions, chown changes ownership, and 777 is dangerous because it gives everyone read, write and execute access.

![output](output.png)

---

<details><summary>Today's steps (the same as in your classroom)</summary>

## Learn
- ls -l shows who can read (r), write (w) and run (x)
- 600 = only me; 644 = me write, everyone read; 777 = everyone everything (dangerous)
- chmod changes permissions, chown changes the owner

## Task
Create a private secret.txt (600) and a readable shared.txt (644), show ls -l and the number form, and explain why 777 is dangerous.

## Run
```bash
bash day-01/permissions.sh
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
