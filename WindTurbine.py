class WindTurbine:
    def __init__(self, radius, efficiency, cut_in_speed, rated_speed, cut_out_speed, max_power):
        self.radius = radius
        self.efficiency = efficiency
        self.cut_in_speed = cut_in_speed
        self.rated_speed = rated_speed
        self.cut_out_speed = cut_out_speed
        self.max_power = max_power

    def calculate_power(self, wind_speed, air_density):
        if wind_speed < self.cut_in_speed or wind_speed > self.cut_out_speed:
            return 0
        elif wind_speed <= self.rated_speed:
            swept_area = self.calculate_area()
            power_output = 0.5 * air_density * swept_area * (wind_speed ** 3) * self.efficiency
            return min(power_output, self.max_power)
        else:
            return self.max_power
    
    def calculate_area(self):
        return 3.14159 * (self.radius ** 2)
    
    def calculate_rpm(self, wind_speed, tip_speed_ratio):
        # tip speed ratio | blade tip speed / wind speed
        # RPM = 60(tsr)(V) / (2πR)
        rpm = (60 * tip_speed_ratio * wind_speed) / (2 * 3.14159 * self.radius)
        return rpm


