from dataclasses import dataclass

@dataclass
class PositionMeasurement:
	time_s: str
	x: float
	y: float
	theta: float
	
	
	
def citaj(f):
	mjerenja = []
	for red in f:
		if "#" not in red:
			mjerenje = red.split(" ")
			vrijeme = float(red[0])
			x = float(red[1])
			y = float(red[2])
			theta = float(red[3])
            
			mjerenje = PositionMeasurement(time_s = vrijeme, x = x, y = y, theta = theta)
			mjerenja.append(mjerenje)

@dataclass
class PositionSensor:
   def ucitaj_iz_datoteke(self, putanja: str):
   		file = open(putanja, "r")
            self.citaj(file)
    
        def load_from_string(self, podaci: str) -> None:
        self.citaj(podaci)

    def procitaj(self, podaci: str) -> None:
        
        
        redovi = podaci.strip()
        for red in redovi:
            red = red.strip()
            
            if red[0] == "#" or red==" ":
                continue
                
            mjerenja = red.split()

                    mjerenje = PositionMeasurement(
                        time_s=float(mjerenje[0]),
                        x=float(mjerenje[1]),
                        y=float(mjerenje[2]),
                        theta=float(mjerenje[3])
                    )

			
		
		