import numpy as np
import pandas as pd
from scipy.spatial.transform import Rotation as R

def convert_to_rotation_matrix(q: np.ndarray, scalar_first=False):
    q = q / np.linalg.norm(q)
    if not scalar_first:
        q = np.roll(q, 1)
    return 2 * np.array([
        [q[0]**2 + q[1]**2 - 0.5, q[1]*q[2] - q[0]*q[3]  , q[0]*q[2] + q[1]*q[3]  ],
        [q[0]*q[3] + q[1]*q[2]  , q[0]**2 + q[2]**2 - 0.5, q[2]*q[3] - q[0]*q[1]  ],
        [q[1]*q[3] - q[0]*q[2]   , q[0]*q[1] + q[2]*q[3]    , q[0]**2 + q[3]**2 - 0.5] 
    ], dtype=np.float16)

q = np.array([2, 0, 1, 1])

print("implemented method: \n", convert_to_rotation_matrix(q, scalar_first=False))
print("scipy output: \n", R.from_quat(q, scalar_first=False).as_matrix())