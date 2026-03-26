import requests


def process_order(user_id, items, membership_type):
    if not user_id:
        return {"status": 400, "message": "user_id is required"}

    if not items:
        return {"status": 400, "message": "items must not be empty"}

    total_amount = 0

    for item in items:
        if "price" not in item or "quantity" not in item:
            continue

        total_amount += item["price"] * item["quantity"]

    # apply membership discount
    if membership_type == "vip":
        total_amount = total_amount * 0.8
    elif membership_type == "staff":
        total_amount = total_amount * 0.5
    else:
        total_amount = total_amount

    # apply bulk discount
    if total_amount > 1000:
        total_amount -= 100

    # call promotion service
    try:
        response = requests.post(
            "http://promotion-service.local/apply",
            json={
                "user_id": user_id,
                "items": items,
                "membership_type": membership_type,
                "total": total_amount,
            }
        )

        if response.status_code == 200:
            data = response.json()
            if "discount" in data:
                total_amount -= data["discount"]
    except Exception:
        pass

    print(f"Final total for user {user_id}: {total_amount}")

    return {
        "status": 200,
        "data": {
            "user_id": user_id,
            "total": total_amount
        }
    }