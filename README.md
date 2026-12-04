# justInvest
Celina Yang - 101299938

## Project Overview
SYSC4810A
Introduction to Network and Software Security

Assignment - justInvest 

Prof. Hala Assal

December 8, 2026

## Prerequisites
* Python 3.12
## Setup & Installation
* Open terminal in project folder

### Enrol the sample users 



### Sign up a new user


### Login 


### Running tests



## Project Structure

### Source Code (`src/`)
* `Problem1c.py`: The access control including operations, roles, user types, and business hours)
* `Problem2c.py`: Handles the passwords including hashing with PBKDF2-HMAC-SHA256
  * `Problem2cEnrolUsers.py`: Enrols the provided sample users into the `passwd.txt` file
* `Problem3a.py`: The Enrollment operations
* `Problem3b.py`: Handling the proactive password checker
* `Problem4a.py`: Login interface
* `Problem4b.py`: Provides the logged in user's menu

### Tests (`tests/`)
* `test_Problem1c.py`
* `test_Problem2c.py`
* `test_Problem3a.py`
* `test_Problem3b.py`
* `test_Problem4ab.py`

### Data Files
* `common_paswords.txt`: The list of common / weak passwords
* `passwd.txt`: The password file in the format of username:use_type:password_hash

## Testing Coverage

### `test_Problem1c.py`

### `test_Problem2c.py`


### `test_Problem3a.py`


### `test_Problem3b.py`


### `test_Problem4ab.py`