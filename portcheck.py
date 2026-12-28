ports=[22,44,1245,2345,5678]
for port in ports:
	if port>1024:
		print("Suspicious!!! ",port)
	else:
		print("All Good!!! ", port)

