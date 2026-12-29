def generate_recommendation(risk_segment, monthly_charges, tenure):

    if risk_segment == "High Risk":
        recommendation = (
            "Offer a special discount and provide personalized support "
            "to improve customer satisfaction."
        )

    elif risk_segment == "Medium Risk":
        recommendation = (
            "Provide loyalty benefits and suggest a suitable service plan."
        )

    else:
        recommendation = (
            "Maintain good customer service and offer loyalty rewards."
        )

    return recommendation


if __name__ == "__main__":

    for risk in ["High Risk", "Medium Risk", "Low Risk"]:

        result = generate_recommendation(risk, 90, 5)

        print("\nRisk:", risk)
        print("Recommendation:", result)