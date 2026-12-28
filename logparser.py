print("--------------- Failed Login --------------")
with open("auth.log") as file:
	for line in file:
		if "Failed" in line:
			print("!!!", line.strip())
