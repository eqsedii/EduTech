# Rich product content merged from the GDITECH catalogue. No prices (added later in admin panel).
WARR = "Warranty and after-sales support available. Confirm the warranty period and what it covers in writing when ordering."
COMMON_SUPPORT = [
 ("Delivery","We deliver countrywide and can arrange installation. Confirm delivery fees and timing when you order."),
 ("Installation","Installation and commissioning support available. Confirm the exact scope for your model."),
 ("Warranty & support",WARR),
 ("Spare parts","Replacement filters, membranes, pumps and fittings are available from our shop."),
]
RO_STAGES = ["Sediment filtration","Sand filtration","Activated carbon filtration","Cartridge filtration","Membrane filtration and reverse osmosis","UV sterilisation / disinfection","Antiscalant dosing, pH adjustment and other conditioning, depending on configuration"]
RO_SOURCES = "Boreholes, dams, rivers, wells, lakes and other raw-water sources, with the correct treatment configuration."
RO_FEAT = ["Multi-source treatment for borehole, dam, river, well and lake water","Options for low and high TDS water","Multi-stage filtration and treatment","Low power use, standard single-phase supply on applicable configurations","Low-noise operation","User-friendly operation","Warranty and after-sales service available"]
RO_SPEC = [("Flow range","250 to 3,000 litres per hour, depending on model"),("Technology","Multi-stage filtration with reverse osmosis"),("Power","Single-phase on applicable configurations"),("Water sources",RO_SOURCES)]
RO_USE = ["Water refilling businesses","Schools and institutions","Hospitals and clinics","Factories and bottling plants","Hotels, restaurants and estates","Homes and apartments"]
RO_NOTE = "Not every model has every feature or capacity. We recommend the right configuration after a water test and a capacity assessment."

def ro(desc_extra=""):
    return dict(desc=["A complete reverse osmosis water treatment system built around your water source and daily demand. "+desc_extra, "Treatment can include "+", ".join(s.lower() for s in RO_STAGES[:5])+" and UV disinfection, configured to the water you actually have. "+RO_NOTE],
                features=RO_FEAT, specs=RO_SPEC, use=RO_USE, stages=RO_STAGES)

# (slug, name, category, caption, image, featured, extra-dict)
# image None => placeholder
CATS=["RO Plants","Vending & ATMs","Refill Stations","Cooking Oil ATMs","Dairy Processing","Business Packages","Stainless Steel Fabrication","Filters & Membranes","Pumps & Dosing","UV & Sterilizers","Valves & Vessels","Chemicals & Accessories"]

MILK = dict(
 desc=["A self-service milk vending ATM for dairy shops, cooperatives and roadside sales. Customers pay and the machine dispenses a measured quantity of fresh milk, with the sales recorded automatically.",
       "Built with a food-grade stainless-steel milk tank and stainless-steel body, it runs on a standard single-phase supply, uses little energy and operates quietly. A portable body with wheels makes it easy to position."],
 features=["High-quality pump","Password-protected PLC controller","Self-cleaning system","Kenyan-shilling settings, with sales from as little as KSh 10","Automatic sales record keeping","Food-grade stainless-steel milk tank and stainless-steel body","Customisation options","Low energy use and quiet operation","Portable body on wheels"],
 specs=[("Reference model","50-litre model; larger capacities available"),("Tank","Food-grade stainless steel"),("Controller","Password-protected PLC"),("Power","Standard single-phase"),("Warranty","Available; confirm terms when ordering")],
 use=["Dairy cooperatives","Milk retail shops","Roadside and market outlets","Supermarkets and estates","Farmers selling directly"])

def oil(l=None, extra=""):
    d=["A cooking oil (salad oil) vending ATM that lets you sell oil by the litre, in any quantity your customer wants, with minimal labour. "+extra,
       "A low-cost way to start or grow a retail business, with cleaner handling and less wastage than decanting by hand."]
    sp=[("Dispensing","Self-service, measured quantity"),("Product","Cooking oil / salad oil")]
    if l: sp.insert(0,("Tank capacity",l))
    return dict(desc=d,features=["Self-service oil dispensing","Measured sales, less wastage","Easy to refill and keep clean","Suited to shops, kiosks and markets","Customisable capacity and finish"],specs=sp,use=["Retail shops and kiosks","Market traders","Wholesalers and distributors","Supermarkets","Households buying loose oil"])

def refill(desc, feats, spec):
    return dict(desc=[desc,"A refill station is one of the quickest ways to open a water business: customers bring their own bottles and pay per litre. Pair it with one of our RO plants for purified water."],
                features=feats,specs=spec,use=["Water refilling businesses","Estates and apartments","Schools and institutions","Shopping centres","Roadside outlets"])

def ss(desc, feats, spec):
    return dict(desc=desc,features=feats,specs=spec,use=["Homes and apartments","Commercial and public buildings","Hotels and offices","Schools and hospitals","Factories and workshops"])

PRODUCTS=[
# ---------------- RO PLANTS (existing) ----------------
("compact-ro-water-purification-plant","Compact RO Water Purification Plant","RO Plants","Blue FRP pre-treatment vessels, stainless control panel and storage tank in one neat system.","p09",True,ro("A compact plant with FRP pre-treatment vessels, a stainless control panel and a storage tank, ideal where space is limited.")),
("skid-mounted-ro-plant-with-booster-pump","Skid-Mounted RO Plant with Booster Pump","RO Plants","Frame-mounted reverse osmosis unit with flow meters, gauges and a multistage pump.","p29",True,ro("A frame-mounted unit with flow meters, pressure gauges and a multistage booster pump for stable pressure.")),
("stainless-steel-ro-system","Stainless Steel RO System","RO Plants","Twin-panel stainless system with vertical multistage pump and filter housings.","p34",False,ro("Stainless steel construction for long life and easy cleaning. Published capacities of our stainless purification systems run from 150 to 1,000 litres per hour.")),
("industrial-ro-plant-blue-membrane-housings","Industrial RO Plant, Blue Membrane Housings","RO Plants","High-capacity reverse osmosis train for factories, schools and estates.","p13",True,ro("A high-capacity reverse osmosis train for factories, schools and estates.")),
("multi-membrane-industrial-ro-unit","Multi-Membrane Industrial RO Unit","RO Plants","Multiple membrane vessels for large daily output and low running cost.","p00",False,ro("Multiple membrane vessels give large daily output at a low running cost per litre.")),
("commercial-ro-treatment-line","Commercial RO Treatment Line","RO Plants","Complete treatment line with pressure gauges and PVC process piping.","p08",False,ro("A complete commercial treatment line with pressure gauges and PVC process piping.")),
("stainless-panel-ro-system","Stainless Panel RO System","RO Plants","Robust RO skid with clear flow indicators, built for daily commercial use.","p02",False,ro("A robust skid with clear flow indicators, built for daily commercial use.")),
("softener-ro-combination-system","Softener + RO Combination System","RO Plants","Twin softener tanks feeding a stainless RO skid for hard-water areas.","p33",False,ro("Twin softener tanks protect the membranes and treat hardness before the RO stage, ideal for hard-water areas.")),
("twin-frp-softener-ro-plant","Twin FRP Softener RO Plant","RO Plants","Installed twin-vessel plant with RO stage and plumbing finished on site.","p01",False,ro("A twin-vessel plant with an RO stage, with plumbing finished on site.")),
("large-scale-water-treatment-installation","Large-Scale Water Treatment Installation","RO Plants","Complete plant room install: vessels, RO skid and stainless storage tank.","p05",False,ro("A complete plant-room installation with vessels, RO skid and stainless storage tank.")),
("outdoor-treatment-skid","Outdoor Treatment Skid","RO Plants","Weather-ready filtration skid suited to borehole and municipal water.","p04",False,ro("A weather-ready filtration skid suited to borehole and municipal water.")),
("packaged-borehole-treatment-plant","Packaged Borehole Treatment Plant","RO Plants","Compact green-vessel plant with pump and filtration for borehole water.","p12",False,ro("A compact packaged plant with pump and filtration designed for borehole water.")),
# ---------------- RO PLANTS (new from GDITECH) ----------------
("home-ro-system","Home RO System","RO Plants","Reverse osmosis purification system for home use.",None,False,ro("Sized for household use, giving safe drinking water from tank, borehole or municipal supply.")),
("school-ro-water-purifier","School RO Water Purifier","RO Plants","Reverse osmosis purification equipment for schools and institutions.",None,False,ro("Built for the daily volume of schools, colleges and other institutions, giving safe drinking water for students and staff.")),
("uf-municipal-water-purifier","UF Municipal Water Purifier","RO Plants","Ultrafiltration, UV and dual RO membranes for municipal or pre-treated water.",None,False,dict(
  desc=["A multi-barrier purifier for municipal or pre-treated water that needs further purification. It combines ultrafiltration with UV sterilisation and dual RO membranes in a stainless steel build.","Dosing, cartridge filtration, a sand filtration tank and an activated-carbon tank prepare the water before it reaches the membranes."],
  features=["Ultrafiltration membrane","UV steriliser","Dosing function","Cartridge filtration","Sand filtration tank","Activated-carbon tank","Dual RO membranes","Stainless steel construction"],
  specs=[("Best for","Municipal or pre-treated water"),("Membranes","Ultrafiltration plus dual RO"),("Construction","Stainless steel")],use=RO_USE[:5],stages=None)),
("stainless-steel-water-purification-system","Stainless Steel Water Purification System","RO Plants","Stainless RO systems from 150 to 1,000 litres per hour.",None,False,dict(
  desc=["A stainless steel water purification system available in several capacities, from small refill stations to large bottling operations.","Final specification depends on your capacity and configuration. We recommend the right model after a water test."],
  features=RO_FEAT,specs=RO_SPEC+[("Available capacities","150, 250, 500, 750 and 1,000 litres per hour")],use=RO_USE,stages=RO_STAGES,
  variants=[("150 litres per hour","Small refill station or household cluster"),("250 litres per hour","Refill station or small school"),("500 litres per hour","Busy refill business or institution"),("750 litres per hour","Larger institutions and light bottling"),("1,000 litres per hour","Bottling plants and large estates")])),
("stainless-steel-bottle-rinsing-system","Stainless Steel Bottle Rinsing System","RO Plants","Stainless bottle-rinsing equipment for refilling and bottle handling.",None,False,dict(
  desc=["Stainless steel bottle-rinsing equipment for water refilling and bottle-handling operations. It speeds up cleaning of returnable bottles and keeps your outlet hygienic.","Configuration, installation and set-up depend on your layout. Request a quotation."],
  features=["Stainless steel construction","Designed for water refilling operations","Suits returnable bottle handling","Quotation based on your set-up"],specs=[("Material","Stainless steel"),("Pricing","Request a quotation")],use=["Water refilling businesses","Bottling plants","Schools and institutions"])),
# ---------------- VENDING & ATMs ----------------
("milk-water-atm-dispenser","Milk / Water ATM Dispenser","Vending & ATMs","Self-service vending ATM with a bright, branded cabinet. Ideal for fresh milk or water.","p03",True,dict(MILK, desc=["A self-service vending ATM with a bright, branded cabinet, suited to fresh milk or purified water."]+MILK["desc"][1:])),
("fresh-milk-atm-front-view","Fresh Milk ATM, Front View","Vending & ATMs","Standalone fresh milk vending unit ready for dairy cooperatives and shops.","p18",False,MILK),
("fresh-milk-atm-side-view","Fresh Milk ATM, Side View","Vending & ATMs","Weather-tough cabinet designed for outdoor roadside and market sites.","p19",False,MILK),
("milk-atm-100-litres","Milk ATM, 100 Litres","Vending & ATMs","100-litre milk vending ATM for higher-volume dairy sales.",None,False,dict(MILK,specs=[("Tank capacity","100 litres")]+MILK["specs"][1:])),
("milk-atm-150-litres","Milk ATM, 150 Litres","Vending & ATMs","150-litre milk vending ATM for busy outlets and cooperatives.",None,False,dict(MILK,specs=[("Tank capacity","150 litres")]+MILK["specs"][1:])),
("wall-mounted-milk-atm","Wall Mounted Milk ATM","Vending & ATMs","Wall-mounted milk vending and dispensing machine that saves floor space.",None,False,dict(MILK,desc=["A wall-mounted milk vending machine that saves floor space, ideal for shops and supermarkets.",MILK["desc"][1]],specs=[("Mounting","Wall mounted")]+MILK["specs"][1:])),
("dairy-milk-dispenser","Dairy Milk Dispenser","Vending & ATMs","Milk dispensing equipment for retail and dairy vending.",None,False,MILK),
("kerosene-atm","Kerosene ATM","Vending & ATMs","Kerosene vending and dispensing ATM for measured retail sales.",None,False,dict(
  desc=["A kerosene vending ATM that dispenses measured quantities, reducing spillage and wastage and making sales quicker and cleaner.","A practical outlet for fuel retailers, shops and community points."],
  features=["Measured, self-service dispensing","Less spillage and wastage","Durable construction for daily use","Customisable capacity"],specs=[("Product","Kerosene"),("Dispensing","Measured quantity")],use=["Fuel retailers","Village shops","Community sales points"])),
# ---------------- REFILL STATIONS ----------------
("purified-drinking-water-station","Purified Drinking Water Station","Refill Stations","Branded purified water station with dispensing taps and a clean tiled counter.","p20",True,refill("A branded purified water station with dispensing taps and a clean tiled counter.",["Dispensing taps for 20-litre and smaller bottles","Clean counter and branding","Works with an RO purification plant","Customisable layout"],[("Type","Counter station")])),
("water-refill-station-sink-unit","Water Refill Station Sink Unit","Refill Stations","Stainless sink-top refill station with branded signage and drainage.","p31",False,refill("A stainless sink-top refill station with branded signage and proper drainage. Table-top stations with an integrated washing sink make bottle rinsing easy.",["Integrated washing sink","Stainless finish","Branded signage","Proper drainage"],[("Type","Table-top with washing sink")])),
("water-refill-station-counter","Water Refill Station Counter","Refill Stations","Full counter-style refill outlet for 20L bottles, ready to trade.","p35",False,refill("A full counter-style refill outlet for 20-litre bottles, ready to trade.",["Full counter layout","Fits 20-litre bottles","Ready to trade on installation"],[("Type","Counter outlet")])),
("refill-rack-with-filtration","Refill Rack with Filtration","Refill Stations","Mini refill system with blue filter housings and a bottle rack.","p28",False,refill("A mini refill system with blue filter housings and a bottle rack, a low-cost way to start.",["Filter housings built in","Bottle rack included","Compact footprint"],[("Type","Mini refill rack")])),
("cabinet-type-water-refilling-station-double-tap","Cabinet Type Water Refilling Station, Double Taps","Refill Stations","Cabinet-style water refilling and vending station with two taps.",None,False,refill("A cabinet-style refilling and vending station with two taps, so two customers can fill at once.",["Two dispensing taps","Enclosed cabinet design","Automatic vending operation"],[("Taps","Two"),("Style","Cabinet")])),
("open-cabinet-double-tap-water-refilling-station","Open Cabinet Double Tap Water Refilling Station","Refill Stations","Open-cabinet water vending and refilling station with two taps.",None,False,refill("An open-cabinet water vending station with two taps for quick, easy bottle filling.",["Two dispensing taps","Open cabinet for easy bottle access"],[("Taps","Two"),("Style","Open cabinet")])),
("table-top-water-refilling-station-with-washing-sink","Table Top Water Refilling Station with Washing Sink","Refill Stations","Table-top water refilling station with an integrated washing sink.",None,False,refill("A table-top refilling station with an integrated washing sink for rinsing bottles before filling.",["Integrated washing sink","Table-top design saves space"],[("Style","Table top"),("Extra","Washing sink")])),
("table-type-water-refilling-station-double-taps","Table Type Water Refilling Station, Double Taps","Refill Stations","Table-type water refilling station with double taps.",None,False,refill("A table-type refilling station with two taps for faster service.",["Two dispensing taps","Table-type design"],[("Taps","Two"),("Style","Table type")])),
("water-refilling-station-single-tap","Water Refilling Station, Single Tap","Refill Stations","Water refilling and vending station with a single dispensing tap.",None,False,refill("A simple, affordable refilling station with a single dispensing tap, ideal for starting out.",["Single dispensing tap","Compact and affordable"],[("Taps","One")])),
# ---------------- COOKING OIL ATMs ----------------
("cooking-oil-atm-salad-oil-atm","Cooking Oil ATM (Salad Oil ATM)","Cooking Oil ATMs","Cooking oil vending machine for measured retail sales.",None,False,oil(None,"Also sold as a salad oil ATM or cooking oil dispenser.")),
("mama-pima-cooking-oil-atm","Mama Pima Cooking Oil ATM","Cooking Oil ATMs","Mama Pima style cooking oil vending ATM and dispenser.",None,False,oil(None,"A Mama Pima style dispenser for selling oil in small, affordable quantities.")),
("salad-cooking-oil-atm-20-litres","Salad Cooking Oil ATM, 20 Litres","Cooking Oil ATMs","20-litre salad and cooking oil ATM for small outlets.",None,False,oil("20 litres")),
("salad-cooking-oil-atm-40-litres","Salad Cooking Oil ATM, 40 Litres","Cooking Oil ATMs","40-litre salad and cooking oil ATM.",None,False,oil("40 litres")),
("salad-cooking-oil-atm-50-litres","Salad Cooking Oil ATM, 50 Litres","Cooking Oil ATMs","50-litre salad and cooking oil ATM.",None,False,oil("50 litres")),
("salad-cooking-oil-atm-100-litres","Salad Cooking Oil ATM, 100 Litres","Cooking Oil ATMs","100-litre salad and cooking oil dispenser for high-volume sales.",None,False,oil("100 litres")),
("stainless-steel-cooking-oil-atm","Stainless Steel Cooking Oil ATM","Cooking Oil ATMs","Stainless steel cooking oil vending machine.",None,False,oil(None,"Stainless steel construction for hygiene, durability and easy cleaning.")),
# ---------------- DAIRY PROCESSING ----------------
("milk-chillers-and-cooling-tanks","Milk Chillers and Cooling Tanks","Dairy Processing","Stainless milk cooling tanks with digital temperature control.",None,False,dict(
  desc=["Milk chillers and cooling tanks keep milk cold and fresh from collection to sale. Food-grade stainless steel throughout, including valves, with an efficient cooling mechanism.","Insulation is designed to keep milk cold for extended periods, even during power interruptions, according to the manufacturer."],
  features=["Digital temperature controller and thermometer","Self-cleaning system","Different capacities available","Keeps milk cold for extended periods, including during power interruptions","Efficient cooling mechanism","Food-grade stainless steel, including valves","Low energy use, quiet operation","Compact design","Standard single-phase power"],
  specs=[("Reference size","200-litre unit; other capacities available"),("Material","Food-grade stainless steel"),("Control","Digital temperature controller"),("Power","Standard single-phase")],use=["Dairy cooperatives","Collection centres","Milk processors","Large dairy farms","Milk retail outlets"])),
("milk-pasteurizer","Milk Pasteurizer","Dairy Processing","Jacketed pasteurizer with agitator, digital gauge and self-cleaning system.",None,False,dict(
  desc=["A jacketed pasteurizer that heats milk evenly and safely, designed to meet KEBS requirements.","Heating can be electric, gas or steam, and dimensions can be customised to your site."],
  features=["Different capacities available","Energy-efficient indirect heating (electricity, gas or steam)","Single- or three-phase power depending on capacity","Agitator for even heating","Digital temperature gauge","Cooling mechanism","Self-cleaning system","Jacketed body","Food-grade stainless steel milk-contact parts","Customisable dimensions"],
  specs=[("Heating","Indirect: electricity, gas or steam"),("Power","Single- or three-phase, depending on capacity"),("Compliance","Designed to meet KEBS requirements"),("Contact parts","Food-grade stainless steel")],use=["Dairy processors","Cooperatives","Yoghurt and ghee producers","Schools and institutions with dairy units"])),
# ---------------- BUSINESS PACKAGES ----------------
("ro-water-purification-business-package","Reverse Osmosis Water Purification Package","Business Packages","Complete RO business package with tank, branding, table and installation.",None,False,dict(
  desc=["Everything you need to open a purified water business in one package.","Contact us for the current package price."],
  features=["Reverse osmosis water purification system","3,000-litre holding tank","Full shop branding","Stainless steel packing table","Heat gun","Delivery and installation","One-year warranty"],specs=[("Includes","RO system, 3,000-litre tank, branding, table, heat gun"),("Service","Delivery and installation")],included=["Reverse osmosis water purification system","3,000-litre holding tank","Full shop branding","Stainless steel packing table","Heat gun","Delivery and installation","One-year warranty"],use=["New water refilling businesses","Entrepreneurs"])),
("water-refill-cooking-oil-atm-combo","Water Refill + Cooking Oil ATM Combo","Business Packages","Two everyday vending categories in one starter package.",None,False,dict(
  desc=["A starter package combining a water refill machine and a cooking oil ATM, giving you two everyday vending categories from one outlet.","Confirm delivery and installation details when ordering."],
  features=["Water refill machine","Cooking oil ATM","Two everyday vending categories"],specs=[("Includes","Water refill machine and cooking oil ATM")],included=["Water refill machine","Cooking oil ATM"],use=["Small shops","Start-up entrepreneurs"])),
# ---------------- STAINLESS FABRICATION ----------------
("stainless-steel-balcony-railings","Stainless Steel Balcony Railings","Stainless Steel Fabrication","Custom stainless steel balcony railing fabrication.",None,False,ss(["Custom fabricated stainless steel balcony railings, built to your dimensions and finish for a clean, durable and low-maintenance result."],["Custom sizes and designs","Corrosion-resistant stainless steel","Low maintenance","Professional finish"],[("Material","Stainless steel"),("Confirm","Grade, thickness, dimensions, finish and installation scope")])),
("stainless-steel-guard-rails","Stainless Steel Guard Rails","Stainless Steel Fabrication","Stainless steel guard rail fabrication.",None,False,ss(["Strong stainless steel guard rails for stairs, platforms, walkways and public areas."],["Strong, corrosion-resistant","Custom sizes","Long service life"],[("Material","Stainless steel"),("Confirm","Grade, thickness, dimensions, finish and installation scope")])),
("stainless-steel-handrails","Stainless Steel Handrails","Stainless Steel Fabrication","Stainless steel handrail fabrication.",None,False,ss(["Custom stainless steel handrails for stairs, ramps and corridors, with a smooth, easy-to-clean finish."],["Smooth, easy-to-clean finish","Custom lengths and shapes","Durable and hygienic"],[("Material","Stainless steel"),("Confirm","Grade, thickness, dimensions, finish and installation scope")])),
("stainless-steel-transport-tanks","Stainless Steel Transport Tanks","Stainless Steel Fabrication","Custom stainless steel transport tanks with baffle plates and valves.",None,False,dict(
  desc=["Custom stainless steel transport tanks for liquids such as milk, water and other products, made to your size and design.","Confirm the exact specification and request a quotation."],
  features=["Custom size and design","Internal baffle plates, up to nine","Anti-corrosion treatment and coating","Breathing valve","Liquid-recovery valve","Anti-overflow valve"],specs=[("Baffle plates","Up to nine"),("Fittings","Breathing, liquid-recovery and anti-overflow valves")],use=["Milk transporters","Water suppliers","Dairy cooperatives","Food and beverage producers"])),
# ---------------- SPARES (existing) ----------------
("pp-sediment-filter-cartridges","PP Sediment Filter Cartridges","Filters & Membranes","Spun polypropylene cartridges that trap sand, rust and suspended particles.","p10",False,{}),
("cartridge-filters-box","Cartridge Filters (Box)","Filters & Membranes","Boxed replacement cartridges for fast, clean servicing.","p14",False,{}),
("vontron-ro-membranes","Vontron RO Membranes","Filters & Membranes","High-rejection 4040 reverse osmosis membranes for industrial plants.","p22",True,{}),
("filter-housing-heads","Filter Housing Heads","Filters & Membranes","Replacement caps and heads for cartridge housings.","p15",False,{}),
("filter-housing-cap","Filter Housing Cap","Filters & Membranes","Spare white housing cap for standard big-blue filter housings.","p17",False,{}),
("electromagnetic-dosing-pump","Electromagnetic Dosing Pump","Pumps & Dosing","Accurate metering pump for chlorine, antiscalant and other chemical dosing.","p11",False,{}),
("dosing-pump-with-control-head","Dosing Pump with Control Head","Pumps & Dosing","Adjustable stroke dosing pump for continuous water treatment.","p16",False,{}),
("stainless-uv-sterilizer","Stainless UV Sterilizer","UV & Sterilizers","Stainless steel UV unit that destroys bacteria and viruses without chemicals.","p23",True,{}),
("uv-sterilizer-with-power-supply","UV Sterilizer with Power Supply","UV & Sterilizers","Long-life UV lamp assembly with ballast, ready for plug-in installation.","p30",False,{}),
("frp-pressure-vessels","FRP Pressure Vessels","Valves & Vessels","Fibreglass softener and filter tanks in a range of sizes.","p25",False,{}),
("manual-control-valve","Manual Control Valve","Valves & Vessels","Heavy-duty multiport manual valve for backwash and service cycles.","p24",False,{}),
("softener-control-valves","Softener Control Valves","Valves & Vessels","Pair of control valves with levers for softeners and sand filters.","p26",False,{}),
("multiport-valve","Multiport Valve","Valves & Vessels","Industrial multiport valve with hand wheel for filter vessels.","p27",False,{}),
("valves-fittings-hose-set","Valves, Fittings & Hose Set","Valves & Vessels","Assorted valves, fittings and flexible hose for plant installation.","p36",False,{}),
("antiscalant-chemical","Antiscalant Chemical","Chemicals & Accessories","Antiscalant that protects RO membranes from scale and extends their life.","p06",False,{}),
("pressure-gauge","Pressure Gauge","Chemicals & Accessories","Glycerine-ready pressure gauge for inlet and outlet monitoring.","p21",False,{}),
("handheld-inkjet-coding-printer","Handheld Inkjet Coding Printer","Chemicals & Accessories","Portable printer for batch codes and dates on bottles and packaging.","p32",False,{}),
]

# Generic detail for spares (no GDITECH source), kept honest and short
SPARE_DESC={
 "Filters & Membranes":"A genuine replacement part for RO and water treatment plants. Regular replacement protects your membranes and keeps your water clean.",
 "Pumps & Dosing":"Accurate chemical dosing for water treatment plants, helping protect membranes and keep disinfection consistent.",
 "UV & Sterilizers":"Chemical-free disinfection that deactivates bacteria and viruses as water passes through.",
 "Valves & Vessels":"Vessels, valves and fittings used to build and service filtration and softening plants.",
 "Chemicals & Accessories":"Treatment chemicals and accessories used to operate and monitor water treatment plants.",
}
