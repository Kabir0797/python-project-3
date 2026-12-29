# Report cards with JSON storage

**Python · 3 of 5**  ·  [All five projects](https://github.com/Kabir0796/Python-mini-project)  ·  [Source code](student_system_v3.py)  ·  [Tests](test_cli.py)  ·  [Previous](https://github.com/Kabir0796/python-project-2)  ·  [Next](https://github.com/Kabir0796/python-project-4)

Save student records between sessions and export an individual report card. A dictionary keyed by student ID (PRN) replaces the earlier linear search.

## Run locally

Use Python 3 with the standard library. From the repository root, run the following commands. The original ZIP can stay closed.

```sh
python student_system_v3.py
```

## Try it

1. Choose **1** to add a fictional student. Use `101` for the PRN and `YYYY-MM-DD` for the date of birth.
2. Enter `Python,Maths`, then `85,95` for marks and `90,80` for attendance. Each list needs one entry per subject.
3. Choose **5** and enter `101`. Open `report_101.txt` to see an average of **90.0**, an **A+** grade and **85%** average attendance.
4. Choose **9** to save and exit. Restart and search for `101` using **2** to verify the JSON round trip.

The program saves `students_data.json` beside the script. Use fictional data because the files include contact details in plain text.

## Run the tests

```sh
python -m unittest -v
```

The tests run the menu in a temporary folder with fictional inputs. Tested with Python 3.12.
