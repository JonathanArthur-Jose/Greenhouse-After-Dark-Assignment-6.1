"""All ten original locations. Each option stores the base effect before equipment."""
from models import Location

SCENES = [
    Location(
        'Scenario 1 — Something Heard You',
        'The pale flower nearest the entrance turns toward your wrist. Its stem lengthens with each beep, slowly lifting itself over the edge of the planter.\n    A much larger shadow shifts behind it.\n    Your monitor has a silent-alert setting. Reaching it will take a few seconds.\n    Night-shift note — “Movement is easiest to hide when nothing can hear where it starts.”',
        {'A': {'text': 'Hold still and carefully switch the monitor to silent alerts.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option A. +5 Garden Points!\n'
                         '        The beeping stops. The flower searches the empty air, then settles. The '
                         'larger shadow remains behind the planting bed.'},
         'B': {'text': 'Press the monitor into your sleeve until the alert finishes.',
               'points': 3,
               'noise': 1,
               'result': 'You chose option B. +3 Garden Points!\n'
                         '        The sound becomes faint enough to slow the flower. You slip past, but '
                         'its stem has already pulled several seedlings from their tray.'},
         'C': {'text': 'Shout for the botanist and run toward the computer.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option C. −4 Garden Points!\n'
                         '        Flowers stretch across the aisle toward your voice. Something heavy '
                         'moves with them, striking a shelf and blocking your easiest route back.'}},
    ),
    Location(
        'Scenario 2 — The Wrong Instructions',
        'The computer recommends increasing the light over the black vine. Beneath the brightest lamp, its coils are crushing a water pipe. In a shadow behind the planter, another section grows loose and healthy.\n    A small opaque cover sits beside the bed.\n    Night-shift note — “Blackvine grows in darkness. Light makes it grip whatever supports it. Shade the entire runner before touching the pipe.”',
        {'A': {'text': 'Increase the lamp brightness, following the computer’s recommendation.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option A. -4 Garden Points!\n'
                         '        The vine contracts sharply. A pipe connection splits, sending water '
                         'across the floor and reducing irrigation pressure.'},
         'B': {'text': 'Fit the opaque cover over the vine and its exposed runners.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option B. +5 Garden Points!\n'
                         '        The coils gradually loosen. Water moves through the pipe again, and the '
                         'vine begins opening its folded leaves.'},
         'C': {'text': 'Wrap a dark cloth around the most tightly wound section.',
               'points': 3,
               'noise': 1,
               'result': 'You chose option C. +3 Garden Points!\n'
                         '        That section releases enough pressure for a trickle of water, but the '
                         'uncovered runners keep gripping the equipment.'}},
    ),
    Location(
        'Scenario 3 — The Silver Passage',
        'The shortest route to the supply cabinet passes beneath broad silver leaves. Your light catches tiny hooks along their undersides. A scrap of the botanist’s sleeve hangs from one.\n    You spot a long planting tool beside the walkway.\n    Night-shift note — “Silverhook catches anything dragged against its spines. Support the stem from above and lift slowly. Never pull caught fabric straight back.”',
        {'A': {'text': 'Take the narrow maintenance route around the bed.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option A. +3 Garden Points!\n'
                         '        You reach the cabinet safely, though the detour delays work on the '
                         'failing plants. The main walkway remains blocked.'},
         'B': {'text': 'Push through and pull free if anything catches.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option B. -4 Garden Points!\n'
                         '        A hook catches your sleeve. Your struggle shakes the whole bed, tears '
                         'several leaves, and draws a pale flower toward your breathing.'},
         'C': {'text': 'Use the planting tool to lift the stems into their overhead supports.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option C. +5 Garden Points!\n'
                         '        You clear the passage without touching the hooked undersides. The route '
                         'stays open for the rest of your work.'}},
    ),
    Location(
        'Scenario 4 — The Fertilizer Thief',
        'Behind the supply cabinet, you find the missing fertilizer bag.\n    A small six-legged creature is chewing a pellet. It deposits fine, dark material beside a root, then reaches for another. Several smaller creatures wait inside a service tunnel.\n    The creature notices you and freezes.\n    Night-shift note — “Soil diggers process the fertilizer before the plants can use it safely. Leave measured portions. They will carry away everything you give them.”',
        {'A': {'text': 'Leave one measured portion at the tunnel and secure the remaining bag.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option A. +5 Garden Points!\n'
                         '        The diggers resume their work, spreading processed nutrients around the '
                         'roots while the main supply stays protected.'},
         'B': {'text': 'Chase the creatures away and pour raw fertilizer into the beds.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option B. -4 Garden Points!\n'
                         '        Concentrated pellets damage the delicate roots. The diggers retreat, '
                         'leaving the remaining fertilizer unprocessed.'},
         'C': {'text': 'Collect some processed soil and place it around the weakest plant.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option C. +3 Garden Points!\n'
                         '        That plant improves, but the other beds still need a reliable supply of '
                         'nutrients.'}},
    ),
    Location(
        'Scenario 5 — The Voice in the Shaft',
        '“Please. I’m hurt.”\n    The voice comes through the ventilation grille beside your head.\n    “Come closer.”\n    It sounds like the botanist, but the words repeat with exactly the same pauses. Beneath the grille, you find a second note pressed into damp soil.\n    Night-shift note — “The hollowstalk copies voices. Its hunting tendril follows a reply through the duct. It carries the same sweet smell as the unopened flowers. Stay away from the opening.”',
        {'A': {'text': 'Whisper that you are coming and look inside.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option A. -4 Garden Points!\n'
                         '        A dark tendril snaps through the grille toward your voice. You stumble '
                         'back, knocking over a nutrient container as it sweeps the floor.'},
         'B': {'text': 'Remain silent and close the local duct shutter using the lever beside the wall.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option B. +5 Garden Points!\n'
                         '        The shutter isolates the side duct while leaving the main ventilation '
                         'route open. Something presses against the metal, then withdraws.'},
         'C': {'text': 'Keep silent and retreat around the far side of the planting beds.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option C. +3 Garden Points!\n'
                         '        You avoid the tendril, but the open duct remains a hazard near the '
                         'control station.'}},
    ),
    Location(
        'Scenario 6 — A Hand Behind the Glass',
        'A hand moves behind the irrigation-room window.\n    The botanist is inside, wearing an emergency breathing mask. A blackvine runner has grown around the sliding door mechanism. She points toward a blackout curtain hanging beside the frame.\n    You draw a circle on the fogged glass. She draws a square beside it and points at the curtain again.\n    Night-shift note — “The irrigation door has a manual release. Shade the runner first. The motor will damage the pipe if it pulls against a tightened vine.”',
        {'A': {'text': 'Cover the whole runner, wait for it to loosen, and use the manual release.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option A. +5 Garden Points!\n'
                         '        The door opens. The botanist steps out and shows you which pipe supplies '
                         'the shared root beds before retreating to the protected service alcove.'},
         'B': {'text': 'Activate the powered emergency opening.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option B. -4 Garden Points!\n'
                         '        The motor tears the runner from its support, damaging a nearby water '
                         'connection. The botanist squeezes through the gap, but irrigation pressure drops '
                         'further.'},
         'C': {'text': 'Shade one section and ease the door open just far enough for her to pass.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option C. +3 Garden Points!\n'
                         '        You free the botanist, though the remaining runner keeps the door '
                         'mechanism partly trapped. She moves to the service alcove to recover.'}},
    ),
    Location(
        'Scenario 7 — Choosing the Right Neighbors',
        'At the central planting bench, you find a field sketch and a failed experiment.\n    In the failed bed, silverhook leaves have caught the pale flowers’ stems. Beside it, a healthy sample has pale flowers above an enclosed blackvine root chamber.\n    Night-shift note — “Pale flowers need upper light and shed nutrient-rich husks. Blackvine uses those husks in a dark lower bed. Keep silverhook separate. Leave a passage for the soil diggers.”',
        {'A': {'text': 'Keep the flowers and vine in separate beds and transfer a handful of husks.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option A. +3 Garden Points!\n'
                         '        The vine receives a small feeding, but continued care will require '
                         'someone to transfer the nutrients manually.'},
         'B': {'text': 'Put silverhook between the flowers and vine to provide shade.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option B. -4 Garden Points!\n'
                         '        The flowers turn toward a distant pump, dragging their stems across the '
                         'hooks. Several blossoms tear away.'},
         'C': {'text': 'Place the flowers above a fully shaded vine chamber, with a husk channel and '
                       'access for the diggers.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option C. +5 Garden Points!\n'
                         '        Light reaches the flowers, nutrients reach the vine, and the diggers '
                         'maintain the shared soil. Oxygen output begins recovering.'}},
    ),
    Location(
        'Scenario 8 — The Sweet Smell',
        'The air beside the central bed smells increasingly sweet.\n    Behind a hanging screen, a tall hollowstalk has wrapped itself around a nutrient return line. Its open mouth resembles a flower until the inside contracts.\n    In the planter below it, the soil is almost dry. A disconnected drip hose lies just out of reach.\n    Night-shift note — “A dry hollowstalk searches beyond its enclosure. Restore the marked drip line from behind the barrier. When the scent fades and the mouth closes, lower the containment screen.”',
        {'A': {'text': 'Strike the stalk with a tool until it releases the pipe.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option A. -4 Garden Points!\n'
                         '        The impact brings its tendril around toward you. You escape behind the '
                         'screen, but it tears the return line loose as it follows.'},
         'B': {'text': 'Reconnect the marked hose with the long tool, wait behind the barrier, and lower '
                       'the screen when the mouth closes.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option B. +5 Garden Points!\n'
                         '        Water reaches the dry roots. The tendril withdraws, the smell fades, and '
                         'the screen keeps the plant inside its enclosure.'},
         'C': {'text': 'Lower the screen immediately and keep your distance.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option C. +3 Garden Points!\n'
                         '        The barrier limits the plant’s reach, but the thirsty stalk continues '
                         'pulling against the nutrient line.'}},
    ),
    Location(
        'Scenario 9 — Air for the Crew',
        'The greenhouse oxygen gauge climbs, but your wrist monitor still reports a shortage in the sleeping quarters.\n    The delivery damper is nearly closed.\n    Its powered test lever would open it instantly. Beside it is a manual wheel with a padded grip.\n    Night-shift note — “Open gradually. A sudden draft bends the pale flowers into the grille. Watch the greenhouse and crew-side gauges together.”',
        {'A': {'text': 'Slowly turn the manual wheel until both gauges begin rising.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option A. +5 Garden Points!\n'
                         '        Fresh air moves into the station without disturbing the plants. The '
                         'crew-side warning changes from critical to recovering.'},
         'B': {'text': 'Open the damper a little and leave it there.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option B. +3 Garden Points!\n'
                         '        Some oxygen reaches the crew, but the restricted opening prevents full '
                         'delivery.'},
         'C': {'text': 'Pull the powered test lever.',
               'points': -4,
               'noise': 2,
               'result': 'You chose option C. -4 Garden Points!\n'
                         '        The damper slams open. A sudden draft bends flowers against the grille, '
                         'obstructing the airflow you were trying to restore.'}},
    ),
    Location(
        'Scenario 10 — The Morning Cycle',
        'At 5:59 a.m., the computer prepares to restore its original daytime program.\n    Every grow lamp will switch on. The fertilizer dispenser will empty a full tray. The greenhouse speakers will play the morning announcement.\n    You have one final decision.\n    Night-shift note — “Check what the system will do after you leave. Save the settings before the countdown ends.”',
        {'A': {'text': 'Delay the morning cycle for one hour and leave instructions for the day crew.',
               'points': 3,
               'noise': 0,
               'result': 'You chose option A. +3 Garden Points!\n'
                         '        You gain time, but the harmful settings remain stored and still need to '
                         'be replaced.'},
         'B': {'text': 'Accept the original program because it is labeled ‘recommended.’',
               'points': -4,
               'noise': 2,
               'result': 'You chose option B. -4 Garden Points!\n'
                         '        Lights flood the vine beds, the dispenser rattles, and the flowers turn '
                         'toward the announcement speakers. The repaired garden begins to struggle again.'},
         'C': {'text': 'Save separate lighting zones, measured fertilizer portions, the hollowstalk drip '
                       'schedule, and silent alerts.',
               'points': 5,
               'noise': 0,
               'result': 'You chose option C. +5 Garden Points!\n'
                         '        The flowers receive light while the vines remain shaded. Water and '
                         'nutrients reach the correct beds. The morning cycle begins quietly.'}},
    ),
]
