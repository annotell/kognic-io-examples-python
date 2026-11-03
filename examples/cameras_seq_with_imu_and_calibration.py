from __future__ import absolute_import

import os.path
from datetime import datetime
from typing import Optional
from uuid import uuid4

import kognic.io.model.scene.cameras_sequence as CSM
from examples.calibration.calibration import create_sensor_calibration
from examples.imu_data.create_imu_data import create_dummy_imu_data
from kognic.io.client import KognicIOClient
from kognic.io.logger import setup_logging
from kognic.io.model import CreateSceneResponse, EgoVehiclePose, Image, Position, RotationQuaternion


def run(client: KognicIOClient, dryrun: bool = True, **kwargs) -> Optional[CreateSceneResponse]:
    print("Creating Cameras Sequence Scene with IMU data and calibration...")

    cam_sensor1 = "RFC01"
    cam_sensor2 = "RFC02"
    metadata = {"location-lat": 27.986065, "location-long": 86.922623, "vehicleId": "abg"}
    examples_path = os.path.dirname(__file__)

    # Ego poses and IMU data are in the reference frame the camera extrinsics map into
    calibration_spec = create_sensor_calibration(f"Collection {datetime.now()}", camera_sources=[cam_sensor1, cam_sensor2])
    created_calibration = client.calibration.create_calibration(calibration_spec)

    ONE_MILLISECOND = 1000000  # one millisecond, expressed in nanos
    start_ts = 1648200140000000000
    end_ts = start_ts + 10 * ONE_MILLISECOND
    imu_data = create_dummy_imu_data(start_timestamp=start_ts, end_timestamp=end_ts, samples_per_sec=1000)

    scene = CSM.CamerasSequence(
        external_id=f"cameras-seq-with-imu-and-calibration-example-{uuid4()}",
        frames=[
            CSM.Frame(
                frame_id="1",
                relative_timestamp=0,
                unix_timestamp=start_ts + ONE_MILLISECOND,
                ego_vehicle_pose=EgoVehiclePose(
                    position=Position(x=0.0, y=0.0, z=0.0),
                    rotation=RotationQuaternion(w=1.0, x=0.0, y=0.0, z=0.0),
                ),
                images=[
                    Image(filename=examples_path + "/resources/img_RFC01.jpg", sensor_name=cam_sensor1),
                    Image(filename=examples_path + "/resources/img_RFC02.jpg", sensor_name=cam_sensor2),
                ],
            ),
            CSM.Frame(
                frame_id="2",
                relative_timestamp=4,
                unix_timestamp=start_ts + 5 * ONE_MILLISECOND,
                ego_vehicle_pose=EgoVehiclePose(
                    position=Position(x=0.1, y=0.0, z=0.0),
                    rotation=RotationQuaternion(w=1.0, x=0.0, y=0.0, z=0.0),
                ),
                images=[
                    Image(filename=examples_path + "/resources/img_RFC11.jpg", sensor_name=cam_sensor1),
                    Image(filename=examples_path + "/resources/img_RFC12.jpg", sensor_name=cam_sensor2),
                ],
            ),
        ],
        calibration_id=created_calibration.id,
        metadata=metadata,
        imu_data=imu_data,
    )

    return client.cameras_sequence.create(scene, dryrun=dryrun, **kwargs)


if __name__ == "__main__":
    setup_logging(level="INFO")
    client = KognicIOClient()

    # Project - Available via `client.project.get_projects()`
    project = "<project-id>"

    run(client, project=project)
