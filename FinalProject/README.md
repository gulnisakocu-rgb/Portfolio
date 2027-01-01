# UGUISU — CubeSat Project

## Learning Goals

- Apply database concepts to the UGUISU project.
- Design a structured system for satellite telemetry data.
- Analyze sensor readings and identify abnormal conditions.
- Present meaningful information through a dashboard.
- Document technical decisions and project contributions.


## Project demonstration

[Live dashboard](https://uguisu-dashboard.muhammadajak27.workers.dev)

## Evidence

- [Project Poster](./Documents/UGUISU-Poster.pdf)
- [Project Presentation](./Documents/UGUISU-Presentation.pdf)
- [Shared Technical Documentation](./TeamProject/README.md)
- [Live Dashboard](https://uguisu-dashboard.muhammadajak27.workers.dev)

## Project Team

- Gülnisa Koçu
- [Asmin Metin](https://github.com/asminmetin/databases-portfolio)
- [Asım Arman Erdoğan](https://github.com/asimarmanerdogan-crypto/Databases2026)
- [Habiba Aladdin Darwish](https://github.com/Habiba-AladdinDarwish/Darwish_Databases_C2026)
- Mohammed
- Yara
- Ubaid

## Shared Project Documentation

UGUISU is a collaborative final project developed by our team.

- [Shared project files](./TeamProject/)
- [Original project repository](https://github.com/asimarmanerdogan-crypto/Databases2026/tree/main/FinalProject)
- [Live UGUISU Dashboard](https://uguisu-dashboard.muhammadajak27.workers.dev)



## Individual Contribution — Dashboard Design

My individual contribution to UGUISU was the collaborative design of the satellite monitoring dashboard together with Mohammed.

Our dashboard connects technical satellite telemetry with a user-oriented visual interface. The design focuses on presenting solar panel measurements and abnormal readings in an accessible form.

This work connects database engineering with data visualization and supports the interpretation of satellite performance.

The database implementation, data preparation, anomaly detection and dashboard form part of our shared seven-member project.

### Evidence

- [Live UGUISU Dashboard](https://uguisu-dashboard.muhammadajak27.workers.dev)
- [Project Poster](Documents/UGUISU-Poster.pdf)
- [Project Presentation](Documents/UGUISU-Presentation.pdf)
- [Shared Technical Documentation](TeamProject/README.md)

## Technical Verification

- [SQL test results](sql-test-results.txt)
- [SQL implementation](TeamProject/database/)
- [Python scripts](TeamProject/scripts/)
- [Project tests](TeamProject/tests/)


## Challenges, Limitations and Future Improvements

### Technical Challenges

- Presenting complex satellite telemetry clearly.
- Connecting database results with dashboard visualization.
- Distinguishing normal readings from detected anomalies.
- Maintaining consistency between source data and exported dashboard data.

### Limitations

- Anomaly detection depends on the available measurements and defined detection rules.
- A detected anomaly does not independently establish its physical cause.
- The project uses historical satellite measurements rather than a verified real-time satellite connection.

### Future Improvements

- Introduce automated data refresh mechanisms.
- Add configurable anomaly thresholds.
- Expand the dashboard with additional filtering options.
- Evaluate real-time telemetry integration.
- Conduct usability testing with potential dashboard users.


## Final Project Reflection

[Read my reflection](../Reflections/ref07.md)


## Visual Evidence

Visualizations based on documented experimental results.

![UGUISU - Detected Type 2 Anomalies](pictures/anomaly-distribution.svg)
