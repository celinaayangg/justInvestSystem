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
* Only Python standard library used 
## Setup & Installation
1. Git clone the project 

```bash
git clone https://github.com/celinaayangg/SYSC4810_Assignment.git
```

2. Navigate to the `src` directory:

```bash
cd SYSC4810_Assignment/src
```
Note: All commands below are run from the src directory
### Enrol the sample users 

```bash
python3 Problem2cEnrolUsers.py
```

### Sign up a new user
```bash
Problem3a.py
```
Enter a username of choice, choose a user type from menu, and enter and confirm password.
The password must:
* be 8 to 12 characters long
* contain at least one lowercase
* contain at least one uppercase
* contain at least one digit
* contain at least one special character from: `! @ # $ % * &`
* not match the username
* not be a common / weak password from file `common_passwords.txt`

### Login 

```bash
python3 Problem4a.py
```
Enter username and password. After login, username, user type, and permitted operations are displayed.
User can select an operation or logout.
* User gets maximum of 3 login attempts before exiting login session
* Tellers can only login during business hours

### Running tests

Running all tests
```bash
python3 -m unittest discover tests -v
```

Running a single test file
```bash
python3 -m unittest tests/test_of_choice -v
```
Replace `test_of_choice` with selected test file of choice
(ie. `test_Problem3a.py` → `python3 -m unittest tests/test_Problem3a.py -v`).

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
* `common_weak_passwords.txt`: The list of common / weak passwords
* `passwd.txt`: The password file in the format of → username:use_type:password_hash

## Testing Coverage

### `test_Problem1c.py`
* Premium client inherits client operations 
* Financial advisor, financial planner, teller inherits employee operations 
* Teller time restriction of 9 - 5 
* Roles that can view account balance, view investment portfolio, modify investment portfolio, view advisor contact details, view planner contact details, view money market instruments, view private consumer instruments 
* Roles without time restrictions can use outside of 9 - 5

### `test_Problem2c.py`
* Check record has been added 
* Correct password verifies 
* Word password fails → different case, space, empty 
* Duplicate usernames fails 
* Invalid usernames → empty, " "
* Invalid user type fails 
* Same password gives different salt and hash 
* Password hash has right format 
* Unknown user returns None → different case (username is case sensitive)
* File created in 0600 mode

### `test_Problem3a.py`
* Verify enrollment adds the record
* A weak / common password is rejected (even if it fits password criteria)
* Duplicate username is rejected
* Invalid usernames are rejected
* Verify that mismatch password is rejected
* Invalid menu choices are rejected and asks users to select again

### `test_Problem3b.py`
* Valid password passes based on password criteria
* Reject out of bound length
* Reject failing criteria password
* Reject special character that is not allowed
* Reject password equal to username or common list

### `test_Problem4ab.py`
* Verify username and password login
* Reject wrong password
* Reject unknown / wrong username
* 3 login fails limit 
* Teller limits (inside and outside business hours
* Non teller user type can login outside business hours
* User type only sees permitted operations 
* Reject invalid choices and ask again
