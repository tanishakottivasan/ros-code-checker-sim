import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/tanisha/ros-code-checker-sim/test_packages/install/good_pick_place'
