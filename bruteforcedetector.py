count={}
with open("auth.log") as file:
	for line in file:
		if "Failed" in line:
			ip=line.split()[-1]
			if ip in count:
				count[ip]=count[ip]+1
			else:
				count[ip]=1

print("====== Analysis =======")
for ip in count:
	count=count[ip]
	if count>=3:
		print("Brute Force:",ip,"-",count, "Failed attempts")
	else:
		print("Ok",ip,"-",count,"attempts")

