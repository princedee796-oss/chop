file= open("data.json","a+")
with('data.json','+') as file:
    file.write({"name": "victor","age":25})
    file.seek(0)
    data= file.read()
    print(data)


# name, location, workers, items