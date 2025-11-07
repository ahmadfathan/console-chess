# Console Chess

A simple chess running on a console

## Board Setup

in X-Y coordinates

  0 1 2 3 4 5 6 7 (x-Axis)
0
1
2
3
4
5
6
7
(y-Axis)

in column-row coordinate

(row)
8
7
6
5
4
3
2
1
 a b c d e f g h (column)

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
