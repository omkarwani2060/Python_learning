def http_status(status):
    match status:
        case 200:
            print("server ok")
        case 404:
            print("Not Found")
        case 500:
            print("Internal Sarver Error")
        case _:
            print("Unknown status")

http_status(200)
http_status(404)
http_status(500)
http_status(493)


