# Student Name: Omar Saif Alrahbi
# Student ID: 22F23181
# Module: Software Quality Assurance
# Project: Tourist Flow and Demand Monitoring System

def classify_tourist_demand(season, tourist_count):
    """
    This function classifies tourist demand based on season and tourist count.
    It uses match-case as a switch statement and if-else conditions.
    """

    season = season.lower()

    match season:
        case "peak":
            if tourist_count >= 1000:
                demand_level = "High Demand"
                recommendation = "Allocate more resources, staff, transport, and accommodation support."
            elif tourist_count >= 500:
                demand_level = "Medium Demand"
                recommendation = "Monitor tourist flow and prepare additional support if needed."
            else:
                demand_level = "Low Demand"
                recommendation = "Maintain normal planning and resource allocation."

        case "off-peak":
            if tourist_count >= 700:
                demand_level = "High Demand"
                recommendation = "Increase monitoring because demand is high for an off-peak period."
            elif tourist_count >= 300:
                demand_level = "Medium Demand"
                recommendation = "Plan moderate resource support."
            else:
                demand_level = "Low Demand"
                recommendation = "Use minimum resources and continue observation."

        case "normal":
            if tourist_count >= 800:
                demand_level = "High Demand"
                recommendation = "Prepare extra tourism facilities and support services."
            elif tourist_count >= 400:
                demand_level = "Medium Demand"
                recommendation = "Maintain standard tourism services with some additional monitoring."
            else:
                demand_level = "Low Demand"
                recommendation = "Normal resources are enough."

        case _:
            demand_level = "Invalid Season"
            recommendation = "Please enter a valid season: peak, normal, or off-peak."

    return demand_level, recommendation


# Main program execution
print("Tourist Flow and Demand Monitoring System")

season_input = input("Enter season (peak, normal, off-peak): ")
tourist_count_input = int(input("Enter tourist count: "))

level, advice = classify_tourist_demand(season_input, tourist_count_input)

print("Demand Level:", level)
print("Recommendation:", advice)
