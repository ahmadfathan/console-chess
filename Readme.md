# Console Chess

A simple chess running on a console

## Board Setup

in column-row coordinate

<img width="340" height="379" alt="image" src="https://github.com/user-attachments/assets/936e1917-4bf6-46f2-a602-7e5ee3eeac10" />

in X-Y coordinates

<img width="340" height="373" alt="image" src="https://github.com/user-attachments/assets/292abef8-0b33-4d2b-aca7-98b2b7c7a8b5" />





## Pre-requisites

### Python

The console game is built using python. You should have python 3.5+ installed in your machine.

### Makefile (Optional)

The source code is also utilized by set of instruction using Makefile. You are required to
install make in your machine.

## Start the Game

To run the game, run this command

```bash
python3 main.py
```

if you want to use Makefile, run this command

```bash
make run
```

## Unit Testing

The source code contains unittest to ensure upcoming changes will not break existing code base.
To run the unittest, run this command

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

if you want to use Makefile, run this command

```bash
make test
```

if you want to run specific unittest, run this command

```bash
python3 -m unittest discover -s tests -p YOUR_TEST_FILE_PATH
```
