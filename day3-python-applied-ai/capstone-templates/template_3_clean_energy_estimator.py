"""Capstone Template 3: Small-Scale Solar & Biomass Clean Energy Estimator.

Run: python3 template_3_clean_energy_estimator.py
"""

from dataclasses import dataclass


@dataclass
class EnergySystemEstimate:
    daily_kwh: float
    solar_panel_kw: float
    annual_diesel_saved_litres: float
    annual_co2_avoided_kg: float
    estimated_annual_savings_ngn: float


def estimate_solar_retrofit(
    daily_load_kwh: float,
    peak_sun_hours: float = 5.2,
    system_efficiency: float = 0.78,
    diesel_price_ngn_per_litre: float = 1150.0,
) -> EnergySystemEstimate:
    """Estimate solar PV sizing and diesel savings for a small Abuja agro-processing unit."""
    solar_kw = daily_load_kwh / (peak_sun_hours * system_efficiency)
    # Typical small diesel generator consumes ~0.38 L per kWh generated
    annual_diesel_litres = daily_load_kwh * 0.38 * 365
    # ~2.68 kg CO2 per litre of diesel burned
    annual_co2_kg = annual_diesel_litres * 2.68
    annual_savings_ngn = annual_diesel_litres * diesel_price_ngn_per_litre

    return EnergySystemEstimate(
        daily_kwh=round(daily_load_kwh, 2),
        solar_panel_kw=round(solar_kw, 2),
        annual_diesel_saved_litres=round(annual_diesel_litres, 1),
        annual_co2_avoided_kg=round(annual_co2_kg, 1),
        estimated_annual_savings_ngn=round(annual_savings_ngn, 0),
    )


if __name__ == "__main__":
    result = estimate_solar_retrofit(daily_load_kwh=18.0)
    print("Solar Retrofit Summary (Abuja Small Food-Processing Unit)")
    print(f"  Daily Load         : {result.daily_kwh} kWh/day")
    print(f"  Recommended PV Size: {result.solar_panel_kw} kW")
    print(f"  Diesel Saved / yr  : {result.annual_diesel_saved_litres:,.1f} L")
    print(f"  CO2 Avoided / yr   : {result.annual_co2_avoided_kg:,.1f} kg")
    print(f"  Est. Fuel Savings  : ₦{result.estimated_annual_savings_ngn:,.0f}/year")
    # TODO (Capstone): Add payback-period calculation & biomass-briquette comparison!
