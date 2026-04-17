<!-- uv  uses  -->
# first we need to check uv --version  , python --version 
<!-- you get output like  -->  # uv 0.11.3 ,Python 3.13.7
# for make sure in your system already installed python and uv 
# after that we are going to create a folder using  uv init --auth , if u already made folder so no need to worry simply use  uv init
# and if u want to use specfic version of python u have to use - uv init auth -- python 3.11
# what if u alreay created a folder then u have to .toml file and change the version then run uv python pin 3.11 after that run uv sync 
# for running main.py file u should use - uv run fastapi dev main.py