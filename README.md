# <center>Django Blog Api</center>
Django Blog Api is a blogging API that handles the basic 
functionality of any blogging platform such as C.R.U.D operations
on post, commenting on post, performing C.R.U.D operations .o post and more.

## Features
- Authentication and Authorization:
    - Implemented user authentication to make sure all post have a user associate to them.
    - Check for authorization whenever a user tries to modify a post or comment to prevent conflict and make sure you can only modify your post and comments.
- Users can perform C.R.U.D operation on post and also comment on their's and others post.
- Jwt Authentication
## Tech Stack 
- Backend: Python, Django, rest_framework, rest_framework_simplejwt
## Getting Started
To run this project locally.
### Prerequisites
- Python
- pip
### Installation
1. Clone this repository and change into its directory
```sh
git clone <this repo url>

# or download the project zip from github

cd ./path/to/cloned_dir
```
2. Setup a virtual environment
```sh
python -m venv .venv

# for Windows(CMD)
.venv\Scripts\activate.bat

# for Windows(Powershell)
.venv\Scripts\activate.ps1

# for macOS and linux
source .venv/bin/activate
```
3. Install dependencies
```sh
pip install -r requirements.txt
```
4. Make and apply migrations
```sh
python manage.py makemigrations
python manage.py migrate
```
5. CreateSuperuser(optional)
```sh
python manage.py createsuperuser
```
6. Run the application
```sh
python manage.py runserver
```
## Contributing
contributions are a great thing, maybe you found a bug, something you feel needs to be changed or maybe it's just as an hobby your contributions are highly welcomed so feel free to contribute.

1. Fork this project repository
2. Create your **Feature branch**
```sh
git checkout -b <feature branch name>
```
3. Make your changes and commit
```sh
git commit -m "<feature commit message>"
```
4. Push your changes to the repository
```sh
git push origin <feature branch name>
```
5. Open up a Pull Request