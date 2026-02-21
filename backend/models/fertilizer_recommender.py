import numpy as np

class FertilizerRecommender:
    def __init__(self):
        # Optimal NPK ranges for common crops (kg/ha)
        self.crop_requirements = {
            'rice': {'N': 80, 'P': 40, 'K': 40},
            'wheat': {'N': 120, 'P': 60, 'K': 40},
            'maize': {'N': 150, 'P': 60, 'K': 60},
            'corn': {'N': 150, 'P': 60, 'K': 60},
            'cotton': {'N': 100, 'P': 50, 'K': 50},
            'sugarcane': {'N': 200, 'P': 80, 'K': 80},
            'chickpea': {'N': 20, 'P': 60, 'K': 40},
            'kidneybeans': {'N': 25, 'P': 60, 'K': 20},
            'pigeonpeas': {'N': 20, 'P': 60, 'K': 40},
            'mothbeans': {'N': 25, 'P': 60, 'K': 20},
            'mungbean': {'N': 25, 'P': 60, 'K': 20},
            'blackgram': {'N': 40, 'P': 60, 'K': 20},
            'lentil': {'N': 20, 'P': 60, 'K': 20},
            'pomegranate': {'N': 20, 'P': 10, 'K': 40},
            'banana': {'N': 100, 'P': 75, 'K': 50},
            'mango': {'N': 20, 'P': 20, 'K': 30},
            'grapes': {'N': 20, 'P': 125, 'K': 200},
            'watermelon': {'N': 100, 'P': 10, 'K': 50},
            'muskmelon': {'N': 100, 'P': 10, 'K': 50},
            'apple': {'N': 20, 'P': 125, 'K': 200},
            'orange': {'N': 20, 'P': 10, 'K': 10},
            'papaya': {'N': 50, 'P': 50, 'K': 50},
            'coconut': {'N': 20, 'P': 10, 'K': 30},
            'jute': {'N': 80, 'P': 40, 'K': 40},
            'coffee': {'N': 100, 'P': 20, 'K': 30}
        }
        
    def recommend(self, crop, current_npk, soil_ph, area_hectares=1):
        """
        Calculate fertilizer requirements
        
        Args:
            crop: str - crop name
            current_npk: dict - {'N': 20, 'P': 15, 'K': 25}
            soil_ph: float - pH value
            area_hectares: float - farm area
            
        Returns:
            dict with fertilizer recommendations
        """
        crop_lower = crop.lower()
        
        if crop_lower not in self.crop_requirements:
            # Use default values if crop not in database
            required = {'N': 100, 'P': 50, 'K': 50}
        else:
            required = self.crop_requirements[crop_lower]
        
        # Calculate deficiency
        n_deficit = max(0, required['N'] - current_npk['N'])
        p_deficit = max(0, required['P'] - current_npk['P'])
        k_deficit = max(0, required['K'] - current_npk['K'])
        
        # Adjust for pH (simplified logic)
        ph_factor = 1.0
        if soil_ph < 6.0:
            ph_factor = 1.2  # Need more due to low availability
        elif soil_ph > 7.5:
            ph_factor = 1.15
        
        # Calculate kg per hectare
        n_needed = n_deficit * ph_factor * area_hectares
        p_needed = p_deficit * ph_factor * area_hectares
        k_needed = k_deficit * ph_factor * area_hectares
        
        # Map to common fertilizers
        urea_kg = n_needed / 0.46  # Urea is 46% N
        dap_kg = p_needed / 0.46   # DAP is 46% P
        mop_kg = k_needed / 0.60   # MOP is 60% K
        
        return {
            'crop': crop,
            'npk_deficit': {
                'N': round(n_deficit, 2),
                'P': round(p_deficit, 2),
                'K': round(k_deficit, 2)
            },
            'fertilizers': {
                'urea_kg': round(urea_kg, 2),
                'dap_kg': round(dap_kg, 2),
                'mop_kg': round(mop_kg, 2)
            },
            'total_cost_estimate': self._estimate_cost(urea_kg, dap_kg, mop_kg),
            'application_schedule': self._get_schedule(crop),
            'warnings': self._get_warnings(soil_ph, current_npk)
        }
    
    def _estimate_cost(self, urea, dap, mop):
        """Estimate fertilizer cost in USD"""
        # Average prices per kg (update with local prices)
        prices = {'urea': 0.30, 'dap': 0.50, 'mop': 0.35}
        total = (urea * prices['urea'] + 
                dap * prices['dap'] + 
                mop * prices['mop'])
        return round(total, 2)
    
    def _get_schedule(self, crop):
        """Get fertilizer application schedule"""
        schedules = {
            'rice': "Apply 50% at planting, 25% at tillering, 25% at panicle initiation",
            'wheat': "Apply 50% at sowing, 50% at first irrigation",
            'maize': "Apply 50% as basal, 50% at knee-high stage",
            'corn': "Apply 50% as basal, 50% at knee-high stage",
            'cotton': "Apply 50% at sowing, 25% at square formation, 25% at flowering"
        }
        return schedules.get(crop.lower(), "Apply 50% at planting, 50% at mid-growth stage. Consult local agricultural extension for specific guidance.")
    
    def _get_warnings(self, ph, npk):
        """Generate warnings based on soil conditions"""
        warnings = []
        if ph < 5.5:
            warnings.append("⚠️ Soil is too acidic (pH < 5.5). Consider lime application before fertilizing.")
        if ph > 8.0:
            warnings.append("⚠️ Soil is too alkaline (pH > 8.0). Add sulfur or organic matter.")
        if npk['N'] > 200:
            warnings.append("⚠️ Excess nitrogen detected. High levels may cause lodging and attract pests.")
        if npk['P'] > 150:
            warnings.append("⚠️ Excess phosphorus detected. May reduce availability of other nutrients.")
        if npk['K'] < 20:
            warnings.append("⚠️ Very low potassium. Critical for plant health and disease resistance.")
        return warnings
