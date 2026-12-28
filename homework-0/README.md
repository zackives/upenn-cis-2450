# Homework 0: Getting Started

### Deadline: Tuesday, February 2, 2027, 11:59pm ET

For this basic setup, you'll configure Python, an IDE, and get started with dashboarding and the Polars toolkit!

## Setting up Your Python and Git Environment

Please go to your Terminal app and try running:

```sh
python --version
```

If it works and returns a version starting with `3.14` (e.g., `3.14.2`), you are great!  If not, please read on...

### Mac OS X

As a Mac user, you should make use of [Homebrew](https://brew.sh/) as your manager of open-source binaries.

If you haven't installed Homebrew yet, you can do so like this:

```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then:

```sh
brew install python@3.14
brew install git
```

### Windows

Run:

```powershell
winget install Python.Python.3.14
winget install Git.Git
```

Agree to terms.

### Linux (Ubuntu)

Here we will use the *deadsnakes* Python repository.

```
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.14
sudo apt install python3.14-venv
sudo apt install git
```

## Visual Studio Code

We will be using [Visual Studio Code](https://code.visualstudio.com/) as our IDE. Download and install for your OS.

## Cloning and Setting Up the Virtual Environment

Choose one of the following approaches:

### Option 1: Using the Terminal

Clone the repository and navigate to the homework directory:

```sh
git clone https://github.com/zackives/upenn-cis-2450.git
cd upenn-cis-2450/homework-0
```

Create a virtual environment:

```sh
python3.14 -m venv .venv
```

Activate the virtual environment:

**Mac OS X / Linux:**
```sh
source .venv/bin/activate
```

**Windows:**
```powershell
.venv\Scripts\activate
```

Install the required packages:

```sh
pip install -r requirements.txt
```

### Option 2: Using Visual Studio Code

Click on **Clone Git Repository...**. Enter `https://github.com/zackives/upenn-cis-2450.git`. Next, create a **New Folder** called `Python`.  **Select as repository destination**.  Hit **Open** to open the checked-out project. And yes, you can **Trust the Authors**.

![Screenshot](images/screenshot.png)
* Open [dashboard.py](dashboard.py)
* Click on the bottom status bar of the VS Code window, where you see "3.14.2 .venv" (it might read slightly differently on your setup).
* Click on "Create Virtual Environment..."
  - Click on "Venv (Creates a .venv virtual environment in the workspace")
  - Select one of the options that reads "Python 3.14.2" (or 3.14.something)
  - Make sure there is a check by `homework-0/requirements.txt` or `requirements.txt`.

Once you select everything, Python should create a *virtual environment* and install the libraries specified for HW0.  This will take a while so please be patient!

## Running

Let's look at some Spotify data!  Now you should be able to find the "Run" icon (it looks like a play button) and click the dropdown right next to it:

![Run-dropdown](images/run-menu-in-context.png)

Click on **Python Debugger: Debug Python File**.  If you have the Terminal open in VSCode, you should see:

```
Dash is running on http://127.0.0.1:8050/

 * Serving Flask app 'dashboard'
 * Debug mode: on
```

Ctrl-click (or Cmd-click on Mac) to open the browser to the dashboard.  Or, open your browser to [http://127.0.0.1:8050](http://127.0.0.1:8050)

## An Issue to Fix

If you run the `dashboard.py` application, you'll find that there is a **bug**. Namely, the songs look OK but if we try to select an artist, we'll often see multiple artists put on the same line, like `24kGoldn;ian dior`. We need to fix this.

Fortunately, a function called `transform_data` takes the Spotify source data and makes changes to the table. We can intercept this point to make our modifications.

To fix this, you should go to **interactive mode** with a Notebook.  Open [homework-0-notebook.ipynb](homework-0-notebook.ipynb) and follow the instructions. Once your code passes the tests, you can update the dashboard source files with content you have vetted with the interactive notebook.

If you save your changes to `transformations.py` after this and refresh your browser -- you should now be able to select individual artists (and there shouldn't be any pairs of artists with semicolons)!

## Submission

Upload `homework-0-notebook.ipynb` and `transformations.py` to Gradescope.