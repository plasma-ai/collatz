"""Replay the original joint evidence and all its guarded native controls."""

from paths import OUTPUT
from util import joint_checks, joint_images, joint_probes

joint_probes.HERE = OUTPUT / 'joint_context'
joint_images.HERE = joint_probes.HERE
joint_checks.main()
