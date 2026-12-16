"""Paint the bay in order, from priming the linen to the last flecks of light."""

import sys

import atmosphere
import composition
import distance
import finish
import materials
import sails
import shipping
import shore
import vessel
import water


def paint(filename):
    materials.strokes.clear()
    materials.stages.clear()

    composition.groundcoat()
    atmosphere.air()
    atmosphere.comb_sky()
    atmosphere.vapor()
    atmosphere.light_edges()
    atmosphere.sun()
    distance.distant()
    distance.mid_rocks()
    distance.cliffwork()

    water.sea_ground()
    shore.shore()
    shore.village()
    water.current()
    water.gold()
    water.reflected_lights()
    water.sail_reflection()
    shipping.traffic()

    vessel.far_deck()
    vessel.hull()
    vessel.cabin()
    vessel.over_side()
    vessel.loose_ends()
    vessel.crew()
    sails.red_sails()
    sails.creased()
    sails.bamboo()
    sails.stays()
    finish.ribbons()
    finish.wake()
    finish.air_notes()
    materials.write(filename)


if __name__ == "__main__":
    paint(sys.argv[1] if len(sys.argv) > 1 else "motions.json")
