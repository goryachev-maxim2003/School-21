def data_types():
    a = []
    a.append(1)
    a.append("hello")
    a.append(2.5)
    a.append(True)
    a.append([1,2,3])
    a.append({"a": "1", "b":"2"})
    a.append((1,2,3))
    a.append({1, 2, 3})
    print([type(i).__name__ for i in a])
if __name__ == '__main__':
    data_types()