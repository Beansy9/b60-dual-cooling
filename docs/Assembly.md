# R7 assembly and hardware

## Check your case first

Use the [A4 templates](CaseFit_R7.pdf). The nominal GPU centre distance is 81.28 mm. The rail design targets 80–86 mm. Fan pitch is GPU pitch plus 42 mm. With 24 mm sleeve engagement, allow 110 mm forward of the metal tail for the flange, 140.4 to the fan intake and 146.4 to the rail face, plus hardware and hoses. Verify your own fan thickness and glass clearance.

The compact base requires four verified 85 × 85 mm pump points, 53–79 mm from floor to lower fan edge and 78–114 mm from pump centre to intake as shown on page 3. Both heels and bars must sit flat. Verify the filter path and sheet thickness. If the pattern or dimensions differ, pause the stand build. An independent top restraint must be fitted to the chassis. Its anchor depends on the case and is not supplied.

## Trial hardware for two cards

| Qty | Part | Use |
| ---: | --- | --- |
| 2 | TL-B12W 120 mm fans | One per duct, 105 mm square holes |
| 16 | M3 × 10 | Eight per gasket frame, into printed pilots only |
| 6 | M4 × 50 | Fan and rail stack at standard positions |
| 2 | M4 × 60 | Lowest fan corners with leg |
| 4 | M4 × 30 hex heads | Slots through bars and legs |
| 2 | M4 × 20 hex heads | Captive rail fasteners |
| 4 | M3 low head floor anchors | Select length against actual floor, washers and recesses |
| As needed | Washers and locking nuts | Match threads, span case slots and check clearance |

These are trial sizes. Check engagement and remaining clearance at every fastener. No screw enters a graphics card.

## Print and dry-fit

- Start with 0.20 mm layers, four walls and a vented ASA setup. For stand parts start with five walls, six top and bottom layers and 40% infill. Check the flange, slots and cable bridges in Preview. Fit a brim if room allows. Print ducts flange down. Support only where you can remove all support material. Use the supplied rail orientations, bars with round pockets up and legs on their sides.
- For TPU use the flat face down, 0.20 mm first and subsequent layers and solid fill. Inspect the three-layer gasket, four-layer plug web and 0.5 mm slit. Check grade-specific temperature limits against the actual warmed assembly. A hardness number alone cannot confirm heat suitability.
- With power disconnected and parts cool, use the 20 × 33 mm test port. Verify the plug, latch, sleeve and any extra cable branch can pass. Start with the largest TPU oval and try smaller options only if the cable remains relaxed. Work the lip through from the outside. Reject a loose plug or one which pinches the wires. The flat gauge cannot check the turn inside the duct.
- Use ASA 11 and 12 to check the bend on the corresponding cards. Use the bare sample first. Off the PC, prepare the eight printed pilots with a trial M3 × 0.5 tap, check depth and clear all debris. Fit one 0.6 mm perimeter gasket under one retainer, relief facing the motherboard PCB edge. Start with 18.8 mm. The smaller sizes have two or three edge notches. Stop if the gasket touches exposed circuitry, folds or drags. Remove samples before powering up.

## Install

1. Insert the four M4 × 30 studs from underneath the bars. Face the slots inwards. Fasten the bars to the verified case points, with recessed floor hardware clear of the sliders. Start with studs 105 mm apart across the case. Fit M4 × 20 rail bolts from the fan side before adding the fans.
2. Feed the unplugged power lead through the glass-side opening and out the GPU end. Fully engage the latch while visible. Support the duct and ease it onto the card. Allow for 24 mm of travel. Check the cable can also be disconnected during removal.
3. Wrap the TPU plug around the cable with its split towards the fan. Seat the tapered lip from the glass side and inspect from the fan end. Leave the broad flange outside. The oval centre sits 34.5 mm forward of the GPU tail. Anchor the power lead separately after the bend. Keep PWM leads along the supports, clear of rotors. Remove the plug before moving the duct.
4. Fit legs and rails loosely. From the intake side assemble each fastener in this order — head, washer, leg at the bottom two corners only, rail, fan, S spacer, A insert, duct flange, washer, locknut. The standard nominal stack before washers and nuts is 40.4 mm, increasing to 48.4 mm at the two legs. Check the fan airflow arrows point towards the 8-pin end and the rear bracket exhaust.
5. Align and secure the independent frame without loading the cards. Check the top restraint, full blade rotation, cable latch, glass, both hoses, filters and rear vents. Recheck the duct and cable bay for debris. Never run an open cable bay or a short sample. If only one card is fitted, provide independent support for the single assembly.
