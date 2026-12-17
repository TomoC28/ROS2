
import csv
import math
import time
from dataclasses import dataclass
from typing import Callable, List, Optional


@dataclass()
class PositionMeasurement:
    time_s: float
    x: float
    y: float
    theta: float

class PositionSensor:

    def __init__(self, datoteka: str):
        self._measurements: List[PositionMeasurement] = []
        self._next_index: int = 0
        self._callback: Optional[Callable[[PositionMeasurement], None]] = None
        self._start_monotonic: float = 0.0            
        self._first_time_s: float = 0.0             
        self._ucitaj(datoteka)

    def _ucitaj(self, datoteka: str):
        with open(datoteka, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):   
                    continue
                dijelovi = line.split()

                mjerenje = PositionMeasurement(
                    time_s=float(dijelovi[0]),
                    x=float(dijelovi[1]),
                    y=float(dijelovi[2]),
                    theta=float(dijelovi[3]),
                )
                self._measurements.append(mjerenje)

    #callback
    def subscribe(self, callback: Callable[[PositionMeasurement], None]):
        self._callback = callback

    def postoji_sljedece(self):
        return self._next_index < len(self._measurements)

    def _sljedece_mjerenje(self):
        m = self._measurements[self._next_index]
        self._next_index += 1
        if self._callback is not None:
            self._callback(m) #robot.position_callback(m)

    def run(self):
        if not self._measurements:  #ako nema mjerenja
            return
        self._start_monotonic = time.monotonic()
        self._first_time_s = self._measurements[0].time_s

        while self.postoji_sljedece():
            m = self._measurements[self._next_index]
            target = self._start_monotonic + (m.time_s - self._first_time_s)
            delay = target - time.monotonic()
            if delay > 0:
                time.sleep(delay)       
            self._sljedece_mjerenje()



class Robot:

    CSV_FIELDS = ["time_s", "x", "y", "theta", "vx", "vy", "v"]

    def __init__(self) -> None:
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.last_time_s = None
        self.count = 0   #broj mjerenja
        
        self.vx = 0.0
        self.vy = 0.0
        self.v = 0.0
        
        self.history = []

    def position_callback(self, m: PositionMeasurement):
        #9
        if self.last_time_s is not None:
            dt = m.time_s - self.last_time_s
            if dt > 0:
                self.vx = (m.x - self.x) / dt
                self.vy = (m.y - self.y) / dt
                self.v = math.sqrt(self.vx ** 2 + self.vy ** 2)

        # 6
        self.x, self.y, self.theta = m.x, m.y, m.theta
        self.last_time_s = m.time_s
        self.count += 1

        #8
        self.history.append({
            "time_s": m.time_s, "x": self.x, "y": self.y, "theta": self.theta,
            "vx": self.vx, "vy": self.vy, "v": self.v,
        })

        print(f"[#{self.count}] t={self.last_time_s:.2f}s  "
              f"x={self.x:.3f} y={self.y:.3f} theta={self.theta:.3f}  "
              f"vx={self.vx:.3f} vy={self.vy:.3f} v={self.v:.3f}")


def save_history(robot: Robot, datoteka: str):
    with open(datoteka, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=Robot.CSV_FIELDS)
        writer.writeheader()                      
        writer.writerows(robot.history)



def main():
    sensor = PositionSensor("position_measurements.txt")
    robot = Robot()
    sensor.subscribe(robot.position_callback)      
    sensor.run()                                
    save_history(robot, "robot_state.csv")
    print(f"Done. {robot.count} measurements, history saved to robot_state.csv")


if __name__ == "__main__":
    main()
