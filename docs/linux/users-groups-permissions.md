---
title: "Users, groups and permissions"
day: 5
date: 2026-12-26
description: "Learn how Linux decides who may read, change or run a file."
tags: [linux, basics]
---

## The idea

Linux gives every file an **owner** and a **group**. Its **permissions** then say who may read it, change it or run it.

## How it works

Think of a shared office. Each person has their own badge, which is like a **user** account. Some badges also belong to a team, which is like a **group**. A cabinet can be open to one person, to a team, or to everyone.

Each file has permissions for three kinds of people:

- **Owner:** the user who owns the file.
- **Group:** other users in the file's group.
- **Others:** everyone else.

Each of the three can have these letters:

| Letter | On a file | On a folder |
| --- | --- | --- |
| `r` (read) | See what is inside | List the names in it |
| `w` (write) | Change what is inside | Add or remove files in it |
| `x` (execute) | Run it as a program | Go into it and reach its files |

A folder needs `x` for `w` to be useful. Also notice that removing a file depends on the **folder**, not on the file. A read-only file in a folder you can write to can usually still be deleted.

### Read the letters

The command `ls -l` shows ten characters at the start of each line. The first one is the type: `-` for a normal file, `d` for a folder. The other nine are three sets of `rwx`, and a `-` means "not allowed". The drawing splits one example into its parts.

<!-- diagram:permissions -->

The numbers are a short way to write the same thing. Add **4** for read, **2** for write and **1** for execute. So `rwx` is 7, `r-x` is 5, and nothing is 0. The command `chmod 750` sets the example above.

### Which set is used?

Linux picks **one** set and stops there. It does not add them together. The drawing shows the order of the questions.

```mermaid
flowchart TD
    A["A user opens a file"] --> B{"Is the user the owner?"}
    B -->|"Yes"| C["Use owner letters"]
    B -->|"No"| D{"Is the user in the group?"}
    D -->|"Yes"| E["Use group letters"]
    D -->|"No"| F["Use others letters"]
```

One account is special. It is called **root**, and it can get past most of these checks. That is why you should not use it for daily work. To run a single task with more power, many systems use the `sudo` command.

The defence is **least privilege**: give only the access that is needed. A common mistake is `chmod 777`, which lets every user read, change and run something. It may make an error go away, but it opens the door to everyone on that computer.

## Example

A small company keeps a salary file on a Linux server. The owner is the payroll worker, the group is `finance`, and the permissions are `rw-r-----`.

The payroll worker can read and change it. Others in `finance` can only read it. A developer with an account on the same server can't open it at all. The folder must be protected too, or someone could replace the file.

## Try it

Use a terminal on Linux, macOS, or Linux inside Windows (WSL). Work in your own home folder, as a normal user and not as root.

```bash
cd ~
id
echo "my plan" > practice-plan.txt
ls -l practice-plan.txt

chmod 600 practice-plan.txt
ls -l practice-plan.txt

chmod u-r practice-plan.txt
cat practice-plan.txt
```

`id` shows your user and groups. After `chmod 600`, only the owner can read and write. The command `chmod u-r` takes read away from the owner, so `cat` should answer "Permission denied", even though the file is yours. Give it back and clean up:

```bash
chmod u+r practice-plan.txt
cat practice-plan.txt
rm practice-plan.txt
```

## Remember

- Every file has an **owner**, a **group** and permissions for **others**.
- `r`, `w` and `x` mean different things on files and folders.
- Give the **smallest** access that works, and avoid `777`.

## Read more

- [Linux manual: chmod](https://man7.org/linux/man-pages/man1/chmod.1.html)
- [Linux manual: how permissions are checked](https://man7.org/linux/man-pages/man7/path_resolution.7.html)
- [GNU: what the permissions mean](https://www.gnu.org/software/coreutils/manual/html_node/Mode-Structure.html)

??? question "Quick check: a file shows `-rw-r-----`. Can a user who is not the owner and not in the group read it?"
    **No.** That user gets the last set, `---`, which allows nothing. (Root is the exception.)
