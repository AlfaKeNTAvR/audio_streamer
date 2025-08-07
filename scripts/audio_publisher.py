#!/usr/bin/env python3
import rospy
import pyaudio
from foxglove_msgs.msg import RawAudio

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CHUNK = 1024


def main():
    rospy.init_node("audio_publisher")
    pub = rospy.Publisher("/audio", RawAudio, queue_size=10)

    p = pyaudio.PyAudio()

    # Use default input device
    stream = p.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK
    )

    rospy.loginfo("Publishing audio...")

    try:
        while not rospy.is_shutdown():
            data = stream.read(CHUNK, exception_on_overflow=False)

            msg = RawAudio()
            msg.timestamp = rospy.Time.now()
            msg.data = bytearray(data)
            msg.format = "pcm-s16"
            msg.sample_rate = RATE
            msg.number_of_channels = CHANNELS
            pub.publish(msg)

    finally:
        stream.stop_stream()
        stream.close()
        p.terminate()
        rospy.loginfo("Audio stream closed.")


if __name__ == "__main__":
    main()
