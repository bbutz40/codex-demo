def process_network_request(request):
    if request["type"] == "activate":
        if request["user_status"] != "active":
            return {"status": "error", "message": "User not active"}
        if request["balance"] < 0:
            return {"status": "error", "message": "Outstanding balance"}
        return {"status": "success", "message": "Service activated"}

    elif request["type"] == "deactivate":
        return {"status": "success", "message": "Service deactivated"}

    else:
        return {"status": "error", "message": "Invalid request type"}
