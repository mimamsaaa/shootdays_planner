# shoot planner

# 

# a simple command line tool i built in python to find the best days for an outdoor shoot over the next 7 days. you give it any city or place name, and it checks the weather forecast to score and rank each day from best to worst.

# 

# how it works

# 

# 1\. takes the place name you type in the terminal and looks up its latitude and longitude using the open-meteo geocoding api.

# 2\. fetches the 7-day weather forecast for those coordinates, grabbing daily rain probability, average cloud cover, sunrise, and sunset times.

# 3\. gives each day a score out of 100. high rain drops the score fast, while light cloud cover around 35% gets the highest points because scattered clouds give softer natural lighting than harsh midday sun.

# 4\. sorts the days from highest score to lowest and prints a clean table so you can pick the best day and plan around sunrise and sunset for golden hour.

# 5\. if you add the --save flag, it writes the ranked table into a csv file so you can open it in excel or google sheets.

# 

# how to run

# 

# first install the required packages:

# bash

# pip install -r requirements.txt

# Use code with caution.

# run the script with any location name:

# bash

# python shoot\_planner.py Pokhara

# Use code with caution.

# if the place has spaces or needs a country name, put quotes around it:

# bash

# python shoot\_planner.py "Sarangkot, Nepal"

# Use code with caution.

# save the output to a csv file:

# bash

# python shoot\_planner.py Kathmandu --save plan.csv

# Use code with caution.

# 

# how to test

# 

# run the unit tests using pytest to check the scoring math and day sorting:

# bash

# pytest

# Use code with caution.

# 

# what i used

# 

# • python (sys.argv, csv)

# • requests to call the open-meteo weather and geocoding apis

# • json parsing and error handling for bad place names or internet issues

# • pytest for unit testing

