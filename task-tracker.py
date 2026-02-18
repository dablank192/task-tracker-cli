from datetime import datetime
import sys

class TaskItem:
	def __init__(self):
		self.todo_list = []
		self.created_at = datetime.now()
		self.updated_at = datetime.now()
		self.id = 0
		self.status = ["to do", "in progress", "done"]
		self.mark = ["mark-to-do", "mark-in-progress", "mark-done"]
		
	def list(self):
		print("id:\t Description: \t Status: \t Created at: \t Updated at:")
		for item in self.todo_list:
		    print(f"{item["id"]}\t {item["desc"]}\t {item["status"]}\t {item["createdAt"].strftime("%Y/%m/%d")}\t {item["updatedAt"].strftime("%Y/%m/%d")}\n")
			
	def add(self, new_desc):
		self.id += 1
		new_item = {}
		new_item.update({"id": self.id, "desc": new_desc, "status": self.status[1], "createdAt": self.created_at, "updatedAt": self.updated_at})
		self.todo_list.append(new_item)
		return "New item added"
		
	def delete(self, id):
		items = [item for item in self.todo_list if item.get("id") == id]
		self.todo_list = items
		print("Task Deleted")
		print("id:\t Description: \t Status: \t Created at: \t Updated at:")
		for items in self.todo_list:
		    print(f"{items["id"]}\t {items["desc"]}\t {items["status"]}\t {items["createdAt"].strftime("%Y/%m/%d")}\t {items["updatedAt"].strftime("%Y/%m/%d")}\n")
		
	def marks(self, status, id):
		if status not in self.mark:
			return "Invalid Command"
		
		status_index = self.mark.index(status)
		new_status = self.status[status_index]

		for item in self.todo_list:
			if str(item["id"]) == str(id):
				item["status"] = new_status
				item["updatedAt"] = datetime.now()
				return f"Task mark as {status}"
		return "ID Not Found"
		
	def list_stat(self, status):
		if status not in self.status:
			return "Invalid Command"
		filtered_items = [item for item in self.todo_list if item.get("status") == status]
		if not filtered_items:
			return f"No task with the status: {status}"
		print(f"\n--- Tasks with status: {status} ---")
		print("id:\t Description: \t Status: \t Created at: \t Updated at:")

		for item in filtered_items:
			print(f"{item['id']}\t {item['desc']}\t {item['status']}\t {item["createdAt"].strftime("%Y/%m/%d")}\t {item["updatedAt"].strftime("%Y/%m/%d")}")
		print("\n")
			
	def update(self, id, new_desc):
		updated_time = datetime.now()
		for item in self.todo_list:
			if item["id"] == int(id):
				item["desc"] = new_desc
				item["updatedAt"] = updated_time.strftime("%Y/%m/%d")
				return "Updated task successfully"
		return "Invalid Task ID"
        


def main():
	task = TaskItem()
	mark = ["mark-to-do", "mark-in-progress", "mark-done"]
	print("="*15 + "TASK MANAGER" + "="*15)
	print("Enter 'exit' or 'quit' to escape")
	
	while True:
		user_input = input("task-cli ").strip()
		
		if user_input.lower() in ["exit", "quit"]:
			sys.exit()
		query = user_input.split()
		if not query:
			continue
		
		if query[0] == "add":
			index = query.index("add") + 1
			desc = query[index]
			print(task.add(desc))
			
		if query[0] == "list":
			if len(query) > 1:
				search = " ".join(query[1:])
				task.list_stat(search)
			else:
				task.list()
			
		if query[0] == "delete":
			index = query.index("delete") + 1
			print(task.delete(index))
			
		if query[0] == "update":
			index = query.index("update") + 1
			new_desc = query.index("update") + 2
			id = query[index]
			desc = query[new_desc]
			print(task.update(id, desc))
			
		if query[0] in mark:
			if len(query) < 2:
				print("Error: Missing ID")
			else:
				command = query[0]
				id = query[1]
				print(task.marks(command, id))
				
	
if __name__ == "__main__":
	main()