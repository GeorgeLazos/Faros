"""Downloads daily AIS files from the Danish Maritime Authority.

Given a range of dates, it fetches the days that are not on disk yet into the dataset
folder (500 to 990 MB zipped per day). Another AIS source later gets its own file
beside this one.

New: in the hackathon the files were downloaded by hand. Plan step 6. Not written yet.
"""
