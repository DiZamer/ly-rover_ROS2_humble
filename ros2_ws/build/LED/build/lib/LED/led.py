#!/usr/bin/env python3
import RPi.GPIO as GPIO
import rclpy
from rclpy.node import Node

class led(Node):
    def __init__(self):
        super.__init__('led')
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(12, GPIO.OUT, initial=GPIO.LOW)
        self.timer_on = self.create_timer(1, self.on)
        self.start_timer = self.create_timer(0.5, self.start)
        
    def on(self):
        GPIO.output(12, GPIO.HIGH)
    
    def off(self):
        GPIO.output(12, GPIO.LOW)

    def start(self):
        self.timer_off = self.create_timer(1, self.off)
        self.start_timer.destroy()

    def __del__(self):
        GPIO.output(12, GPIO.LOW)

def main(args=None):
    rclpy.init(args=args)
    node = led()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()