#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import tkinter as tk
import threading

class BronchoGUI(Node):
    def __init__(self):
        super().__init__('broncho_gui')
        # Create a publisher that talks to your Gazebo controller
        self.publisher_ = self.create_publisher(Float64MultiArray, '/position_controller/commands', 10)
        
        # Build the Window
        self.root = tk.Tk()
        self.root.title("Bronchoscope Airway Navigator")
        self.root.geometry("400x150")
        
        # Add a Label
        label = tk.Label(self.root, text="Distal Tip Bending Angle (Radians)", font=("Arial", 12))
        label.pack(pady=10)
        
        # Add the Slider (matching your URDF limits of -1.57 to +1.57)
        self.slider = tk.Scale(self.root, from_=-1.57, to=1.57, resolution=0.01, 
                               orient=tk.HORIZONTAL, length=300, 
                               command=self.publish_angle)
        self.slider.pack()

    def publish_angle(self, val):
        # Package the slider value into the Float64MultiArray and publish
        msg = Float64MultiArray()
        msg.data = [float(val)]
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    gui_node = BronchoGUI()
    
    # Run ROS 2 spin in a background thread so it doesn't block the GUI
    spin_thread = threading.Thread(target=rclpy.spin, args=(gui_node,), daemon=True)
    spin_thread.start()
    
    # Start the Tkinter window loop
    gui_node.root.mainloop()
    
    rclpy.shutdown()

if __name__ == '__main__':
    main()