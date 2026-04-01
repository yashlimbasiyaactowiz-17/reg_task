import re


text = """
Hello, my name is Arjun Mehta and I am 24 years old. I was born on 12-07-2000
in Ahmedabad, Gujarat. My PIN code is 380015 and my alternate PIN is 560001.

You can reach me at arjun.mehta@gmail.com or my office email arjun.m@techcorp.co.in.
My personal website is https://www.arjunmehta.com and my portfolio is
http://portfolio.arjun.in

My primary phone is +91-9876543210 and secondary is 9988001122.
My office landline is 022-27653489 and USA contact is +1-800-555-0199.

I completed my 10th in 2016 with 88.4% marks and my 12th in 2018 with 92.7%.
I graduated B.Tech in 2022 with a CGPA of 8.75 out of 10.

My Aadhaar number is 4567-8901-2345 and PAN card is ABCDE1234F.
My IP address at office is 192.168.1.105 and server IP is 203.0.113.47.

I was last active on 01/03/2026 and my subscription expires on 31-12-2026.
My appointment is scheduled at 10:30 AM and meeting is at 02:45 PM.

I paid Rs.15000 for my laptop, Rs.2999 for software, and $199 for a US course.
My account balance is INR 1,05,000 and credit limit is INR 50,000.
"""

# all numbers 
pattern = r"\d+"
print(re.findall(pattern, text))


# age of arjun 
pattern = r"\d+"
print(re.search(pattern, text).group())


# pin code 
pattern = r"\b\d{6}\b"
print(re.findall(pattern, text))

# date of birth 
pattern = r"\b\d{2}-\d{2}-\d{4}\b"
print(re.findall(pattern, text)[0])

# all email address
# pattern = r"\w+.\w+\@\w+\.\w+|\w+.\w+\@\w+\.\w+\.[a-z]{2}"
pattern = r"\w+\.[a-zA-Z0-9]+@+\w+.\w{2,3}+\.+\w{2,3}"
print(re.findall(pattern, text))

# all url 
pattern = r"[a-zA-Z]+:+\/+\/+\w+.\w+.\w+"
print(re.findall(pattern, text))

# all formate number 
pattern = r"\d{10}|\+\d{2}+-+\d{10}|\+\d+-\d+-\d+-\d+|\d+-\d{8}"
print(re.findall(pattern, text))

# percenta
pattern = r"\d+.\d+%"
print(re.findall(pattern, text))

# date 
pattern = r"\d{2}-\d{2}-\d{4}|\d{2}\/\d{2}\/\d{4}"
print(re.findall(pattern, text))

pattern = r"\d{1,2}[-/]\d{1,2}[/-]\d{2,4}"
print(re.findall(pattern, text))

# time
pattern=r"\d+:\d+\s+\w+"
print(re.findall(pattern, text))

#adhar 
pattern = r"\d{4}-\d{4}-\d{4}"
print(re.findall(pattern, text))

# pancard
pattern = r"[A-Z]{5}+[0-9]+\w{1}"
print(re.findall(pattern, text))

# ip address
pattern = r"\d{3}+\.\d+\.\d[1,3]+\.\d+"
print(re.findall(pattern, text))

# 
pattern = r"^...\....\....\....\....$"
text = "123.456.abc.def.34323"
print(re.findall(pattern, text))

