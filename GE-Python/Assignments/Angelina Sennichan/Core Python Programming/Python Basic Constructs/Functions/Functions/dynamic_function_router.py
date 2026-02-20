def invoke(command_name, commands_dict):
    if command_name in commands_dict:
        func = commands_dict[command_name]
        return func()
    else:
        return "Command not found"

commands = {"start": lambda: "System started"}
result = invoke("start", commands)
print(result)
