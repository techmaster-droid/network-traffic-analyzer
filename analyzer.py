

with open("logs/network_logs.txt", "r") as file:
	content = []
	for line in file:
		content_word = line.strip().split(",")
		if len(content_word) == 3:
			content_pair = [content_word[0], content_word[1], content_word[2]]
			content.append(content_pair)

protocol_count ={}
source_count = {}

for source, destination, protocol in content:
	print(f"Source: {source}")
	print(f"Destination: {destination}")
	print(f"Protocol: {protocol}\n")
	protocol_count[protocol] = protocol_count.get(protocol, 0) + 1
	source_count[source] = source_count.get(source, 0) + 1

print(f"TCP: {protocol_count['TCP']} connections")
print(f"UDP: {protocol_count['UDP']} connections\n")

connections = 0
most_active_source =""

for i in source_count:
	if source_count[i] > connections:
		most_active_source = i
		connections = source_count[i]
	


print(f"Most Active Source IP: {most_active_source}")
print(f"Connections: {connections}\n")

for i in source_count:
	if source_count[i] >= 3:
		print(f"ALERT: High connection volume from {most_active_source}")
		print(f"Connections: {connections}\n")
