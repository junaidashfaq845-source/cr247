# -*- coding: utf-8 -*-
# Per-service page content. points = (title, text); faqs = (question, answer); related = slugs.
SVC = {
"emergency-car-recovery": dict(
 lead="Breakdowns and accidents do not wait for office hours. Call or WhatsApp at any time, share your location pin and where the car needs to go, and we arrange a recovery truck.",
 points=[("Day and night","Our phone and WhatsApp are open 24 hours, every day of the week."),("Send a location pin","A WhatsApp pin removes guesswork on long highways and in large communities."),("Safety first","Hazard lights on, passengers clear of traffic, then call us.")],
 faqs=[("What should I do while I wait?","Switch on your hazard lights, keep passengers away from moving traffic where possible, and stay in touch with us if you need guidance."),("Is emergency recovery available in every emirate?","We serve Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Fujairah, Umm Al Quwain and Al Ain. We confirm availability for your exact location when you contact us.")],
 related=["vehicle-towing","breakdown-recovery","accident-recovery"], kw="ريكفري سيارات طوارئ | ريكفري 24 ساعة | سحب سيارات طوارئ | ريكفري قريب مني"),
"vehicle-towing": dict(
 lead="When a car cannot be driven, towing moves it from where it stopped to the address you choose, whether that is a garage, a dealership or your home.",
 points=[("Flatbed method","The car rides on the truck bed, so wheels, gearbox and tyres are not dragged."),("Any destination","Garage, workshop, dealership, home or another emirate."),("Tell us the car","Make, model and gearbox type help us send the right truck.")],
 faqs=[("Can you tow a car to another emirate?","Yes. Give us the pick-up point and the destination and we send a quote on WhatsApp."),("Do I have to be there when the car is collected?","Tell us if someone else will hand over the keys so we can plan the pick-up properly.")],
 related=["flatbed-towing","recovery-to-garage","breakdown-recovery"], kw="سحب سيارات | خدمة سحب السيارات | سطحة سحب سيارات | سحب سيارات الإمارات"),
"breakdown-recovery": dict(
 lead="Engine trouble, overheating, a failed gearbox or a warning light that will not clear can leave you stranded. We recover the car so you are not waiting at the roadside, and take it where you want it.",
 points=[("Common causes","Engine, gearbox, overheating, fuel and electrical faults."),("Simple fix first","A flat battery or tyre can often be fixed on the spot instead of towing."),("Stay safe","Pull over as far as you can and switch on your hazard lights.")],
 faqs=[("Will you tow my car if it only needs a jump start?","Often a jump start solves it on the spot. Describe the problem and we suggest the simplest fix."),("Can you take the car to my own mechanic?","Yes. Send us the workshop address and we deliver the car there.")],
 related=["battery-jump-start","flat-tyre-assistance","recovery-to-mechanic"], kw="إنقاذ سيارات معطلة | سحب سيارة معطلة | ريكفري تعطل السيارة | سطحة سيارات معطلة"),
"accident-recovery": dict(
 lead="After a collision, a damaged car should not be driven. We load it carefully on a flatbed and deliver it to your garage, workshop or repair centre.",
 points=[("Damaged vehicles","Cars with bent wheels, fluid leaks or damaged suspension can still be loaded on a flatbed."),("Reporting first","Complete the reporting and insurance steps that apply to you, then tell us where the car should go."),("Garage of your choice","We deliver to the workshop named on your claim or your own repairer.")],
 faqs=[("Can you recover a car after an accident on a highway?","Yes. Send your location pin and the direction you were travelling and we plan the recovery."),("Where do you take the car?","To the garage, workshop or repair centre you choose, in the same emirate or another.")],
 related=["flatbed-towing","recovery-to-garage","emergency-car-recovery"], kw="سحب سيارات الحوادث | ريكفري حوادث | سطحة حوادث | نقل سيارة متضررة"),
"flatbed-towing": dict(
 lead="A flatbed lifts the whole car off the road. It is the safest way to move low, luxury, all-wheel-drive and damaged vehicles, and the method we use for our towing jobs.",
 points=[("No wheel drag","All four wheels stay off the road, protecting the drivetrain and tyres."),("Good for low cars","Ramp loading suits cars with little ground clearance."),("Strapped down","The vehicle is secured on the bed before it moves.")],
 faqs=[("Why a flatbed rather than a hook tow?","With all wheels off the road, gearboxes, differentials and tyres are not stressed. That matters most for automatics, all-wheel drive and low cars."),("Can a flatbed carry more than one car?","Tell us how many vehicles and their sizes and we confirm what is possible.")],
 related=["vehicle-towing","luxury-car-transport","accident-recovery"], kw="سطحة | سطحة سيارات | خدمة سطحة | سطحة قريبة مني"),
"luxury-car-transport": dict(
 lead="High-value cars deserve careful handling. We move them on a flatbed, strapped down, from pick-up to drop-off, for moves between homes, showrooms, workshops and events.",
 points=[("Careful loading","Slow, controlled loading with the right straps."),("Planned moves","Tell us the model and any modifications so we plan the equipment."),("Between emirates","Showroom, home or workshop, in any emirate we serve.")],
 faqs=[("Can you move a luxury car between emirates?","Yes. Share the pick-up and drop-off addresses and we reply with a quote."),("Can you collect cars for a showroom or event?","Tell us the date, place and number of cars and we confirm availability.")],
 related=["sports-exotic-car-transport","flatbed-towing","recovery-to-dealership"], kw="نقل سيارات فاخرة | سطحة سيارات فاخرة | نقل سيارات بين الإمارات | نقل سيارات vip"),
"sports-exotic-car-transport": dict(
 lead="Low sports cars and exotic cars need more than a standard tow. They move on a flatbed, never on their wheels, with ground clearance and bodywork in mind.",
 points=[("Low clearance","Tell us if the car is lowered so we plan the right loading method."),("Ramp and straps","Secured on the bed with straps designed to hold the car."),("Share the details","Make, model and any front splitters or modifications.")],
 faqs=[("Can you carry a lowered car?","Send us the model and ride height if you know it and we confirm the equipment before sending a truck."),("Can you take a car to a track day or event?","Share the date and venue and we confirm whether we can help.")],
 related=["luxury-car-transport","flatbed-towing","accident-recovery"], kw="نقل سيارات رياضية | نقل سوبر كار | سطحة سيارات رياضية | نقل سيارات مرتفعة الثمن"),
"suv-4x4-recovery": dict(
 lead="SUVs and 4x4s are heavier and often taller or modified. Tell us the make and model and we plan the truck and the loading method around your vehicle.",
 points=[("Weight matters","Larger SUVs need the right truck, so tell us the model."),("Modified vehicles","Lift kits, roof racks and bigger tyres change how a car loads."),("Off-road too","Stuck in sand or soft ground? See our desert and off-road recovery.")],
 faqs=[("Can you tow large SUVs?","Tell us the make and model and we confirm the right truck before we send it."),("Can you recover a lifted or modified 4x4?","Send us a photo and a short description and we confirm what is possible.")],
 related=["desert-off-road-recovery","winching-services","flatbed-towing"], kw="ريكفري سيارات دفع رباعي | سحب سيارات الدفع الرباعي | سطحة دفع رباعي | ريكفري لاند كروزر"),
"recovery-to-garage": dict(
 lead="Needs repair but cannot be driven there? We take the car straight to your chosen garage or workshop, so you do not have to arrange anything else.",
 points=[("Your workshop","Send the name or location of the garage."),("Any emirate","Within your emirate or across to another."),("Before it closes","Tell us the workshop's closing time so we plan the drop-off.")],
 faqs=[("Can you deliver the car to a garage in another emirate?","Yes. Share the pick-up and drop-off locations and we reply with a quote."),("Can you collect the car from my home?","Yes. Give us the address and a convenient time.")],
 related=["recovery-to-mechanic","recovery-to-dealership","vehicle-towing"], kw="نقل سيارة إلى الكراج | سحب سيارة للورشة | سطحة ورشة | سحب سيارة إلى الصيانة"),
"recovery-to-mechanic": dict(
 lead="Prefer your own mechanic? We deliver the vehicle to the one you trust, so the diagnosis and repair happen where you want them.",
 points=[("Your choice of mechanic","Send us the location or pin."),("From home or roadside","We collect from the roadside, a car park or your driveway."),("Tell us the fault","A short description helps the mechanic prepare.")],
 faqs=[("Do you choose the mechanic?","No. You choose, and we take the car there."),("Can you wait until the mechanic opens?","Tell us the opening hours when you call and we plan the drop-off around them.")],
 related=["recovery-to-garage","breakdown-recovery","vehicle-towing"], kw="سحب سيارة إلى الميكانيكي | نقل سيارة للميكانيكي | سطحة ميكانيكي"),
"recovery-to-dealership": dict(
 lead="Warranty or scheduled work at the dealership? We transport the car there on a flatbed, so it arrives without extra miles on the clock.",
 points=[("Dealer service centres","Send the branch name or location."),("Warranty and recall work","Move a car you do not want to drive."),("Delivery back","Tell us if you also need the car returned.")],
 faqs=[("Can you take a car to a dealership in another emirate?","Yes. Share both addresses and we send a quote."),("Can you bring the car back after service?","Yes. Tell us when you request the first move.")],
 related=["recovery-to-garage","luxury-car-transport","flatbed-towing"], kw="نقل السيارة إلى الوكالة | سحب سيارة للوكالة | سطحة وكالة"),
"desert-off-road-recovery": dict(
 lead="Stuck in sand or soft ground? A winch-equipped recovery truck can pull the vehicle back to firm ground. Tell us where you are and send photos if you can.",
 points=[("Send photos","A picture of the vehicle and terrain helps us plan."),("Location is key","Share a pin and the nearest road or landmark."),("Stay with the vehicle","Keep water and a charged phone with you.")],
 faqs=[("Can you recover a car stuck in sand?","Send your pin and photos and we confirm what is possible and which equipment to bring."),("Can you reach tracks away from the main road?","It depends on the terrain. Share your pin and a description and we confirm.")],
 related=["winching-services","suv-4x4-recovery","roadside-assistance"], kw="إنقاذ سيارات في الصحراء | سحب سيارة عالقة في الرمل | ونش صحراء | ريكفري صحراء"),
"winching-services": dict(
 lead="Some vehicles cannot be driven or loaded the normal way, for example when they are off the road, in a ditch or in a tight spot. Winching brings them back to where a truck can load them.",
 points=[("Describe the situation","Tell us where the vehicle is and what is around it."),("Photos help","One or two pictures show us the angle and access."),("Then loaded","Once on firm ground, the vehicle goes onto the flatbed.")],
 faqs=[("Can you winch a car out of a ditch or off an embankment?","Send photos and your pin and we confirm what is possible."),("Do you winch before towing?","Yes, where needed. Winching brings the vehicle to a place where it can be loaded safely.")],
 related=["desert-off-road-recovery","accident-recovery","suv-4x4-recovery"], kw="خدمات الونش | ونش سيارات | ونش سحب | ونش إنقاذ سيارات"),
"commercial-vehicle-towing": dict(
 lead="Vans, pick-ups and light commercial vehicles keep a business moving. When one stops, we tow it so you can get back to work sooner.",
 points=[("Vans and pick-ups","Tell us make, model and approximate weight."),("Loaded vehicles","If it carries goods, tell us before we arrive."),("Business accounts","Ask us about regular towing for your fleet.")],
 faqs=[("What commercial vehicles can you tow?","Light commercial vehicles such as vans and pick-ups. For larger vehicles, tell us the model and we confirm."),("Can you tow a vehicle with goods inside?","Please tell us in advance so we plan the right equipment.")],
 related=["vehicle-towing","flatbed-towing","breakdown-recovery"], kw="سحب المركبات التجارية | سحب سيارات تجارية | سطحة شاحنات | سحب فان"),
"motorcycle-recovery": dict(
 lead="Bikes need to be held upright and strapped properly. We carry motorcycles on a flatbed and take them to your workshop, home or dealer.",
 points=[("Strapped upright","Secured on the bed to prevent movement."),("Any type of bike","Sport bikes, cruisers, scooters and more."),("Tell us the bike","Make, model and whether it rolls help us plan.")],
 faqs=[("Can you recover a motorcycle after a fall?","Yes. Tell us where it is and whether it rolls and we arrange the pick-up."),("Can you move a bike to another emirate?","Yes. Share the pick-up and drop-off and we reply with a quote.")],
 related=["flatbed-towing","vehicle-towing","roadside-assistance"], kw="سحب الدراجات النارية | سطحة دراجات نارية | نقل دراجة نارية | ريكفري موتوسيكل"),
"battery-jump-start": dict(
 lead="A flat battery can often be jump started on the spot so the car runs again. If the battery cannot hold charge, we can replace it at the garage or at your location, and recover the car to the garage if it will not start.",
 points=[("Jump start","Tell us where the car is and what it does when you turn the key."),("Car details","Make, model and whether it clicks or stays silent help us advise."),("If it fails","A battery that cannot hold charge is replaced at the garage or on site; we recover the car if needed.")],
 faqs=[("How do I know it is the battery?","Slow cranking, clicking or dim lights are common signs. Describe it to us and we advise."),("Will a jump start always work?","Not always. If the battery is worn out, it needs replacing.")],
 related=["battery-replacement","tyre-replacement","flat-tyre-assistance"], kw="شحن بطارية السيارة | تشغيل سيارة بالكيبل | تلقيط بطارية | مساعدة بطارية"),
"battery-replacement": dict(
 lead="Weak or dead battery? We can test and replace it at our garage, or at your location where it is practical. If the car will not start and cannot be fixed on the spot, we recover it to the garage on a flatbed.",
 points=[("Garage or on site","Our main focus is the garage, and we can also replace batteries at your location where practical."),("Right battery","Size and type depend on the car, so tell us make, model and year."),("Will not start?","We can try a jump start, or recover the car to the garage.")],
 faqs=[("How do I know I need a new battery?","Slow cranking, dashboard warnings or a battery that keeps going flat are common signs."),("Can you replace the battery at the roadside?","Yes, where it is practical. Tell us your location and car model and we confirm. Some cars are better done at the garage.")],
 related=["battery-jump-start","tyre-replacement","flat-tyre-assistance"], kw="تبديل بطارية السيارة | تغيير بطارية | بطارية سيارة | بطارية جديدة للسيارة"),
"flat-tyre-assistance": dict(
 lead="Flat or damaged tyre? We can help at the roadside by fitting your spare or arranging a replacement, or recover the car to our garage for a proper check, repair or replacement.",
 points=[("Roadside help","Spare tyre fitted where the spot is safe and the spare is in good condition."),("Garage check","The tyre is inspected, repaired when it can be and replaced when it cannot."),("Do not drive on it","Driving on a flat tyre can damage the wheel and suspension.")],
 faqs=[("Can you fix a flat tyre at the roadside?","Often yes: we fit your spare or help arrange a replacement. Tell us your location and the situation and we confirm."),("Can a flat tyre be repaired?","It depends on the damage. The garage checks it and tells you whether it can be repaired or needs replacing.")],
 related=["tyre-replacement","battery-replacement","battery-jump-start"], kw="مساعدة الإطار المثقوب | إصلاح بنشر | إطار مفرغ | سحب سيارة إطار مثقوب"),
"tyre-replacement": dict(
 lead="Need new tyres? Send your tyre size and car model on WhatsApp for a quote. Tyres can be fitted at our garage, or at your location where it is safe and practical. If the car cannot be driven, we recover it to the garage on a flatbed.",
 points=[("Garage or roadside","Our main focus is the garage, and we can also replace tyres at your location when conditions allow."),("Tyre size","Find it on the sidewall, for example 265/60 R18, or send a photo."),("Cannot drive it?","We recover the car to the garage on a flatbed.")],
 faqs=[("Can you replace tyres at the roadside?","Yes, where it is safe and practical. Tell us your location, the tyre size and the situation, and we confirm whether we can do it on the spot or recommend the garage."),("Do I need to know my tyre size?","It helps. The size is printed on the tyre sidewall and in the vehicle manual. If you are unsure, send a photo.")],
 related=["flat-tyre-assistance","battery-replacement","battery-jump-start"], kw="تبديل إطارات السيارة | تغيير كفرات | إطارات جديدة | تبديل كفر"),
"car-lockout-service": dict(
 lead="Keys locked inside, or lost? Tell us your location and car model and we help you get back in, so you can carry on with your day.",
 points=[("Tell us the car","Make, model and year change how we approach it."),("Proof of ownership","We may ask you to confirm the vehicle is yours."),("Location","Home, work, mall or roadside; share a pin.")],
 faqs=[("Can you open my car if the keys are inside?","Call us with your location and car model and we confirm how we can help."),("Do you need proof that the car is mine?","We may ask for a document or ID that matches the vehicle.")],
 related=["roadside-assistance","battery-jump-start","emergency-car-recovery"], kw="فتح السيارة عند نسيان المفتاح | فتح سيارة مقفلة | مفتاح داخل السيارة | فتح باب السيارة"),
"roadside-assistance": dict(
 lead="Practical help at the roadside when your car stops, from setting up for safety to deciding the next step: jump start, tyre help, lockout or recovery.",
 points=[("One number","Call or WhatsApp and describe the problem."),("The simple fix first","We suggest the quickest solution before recommending a tow."),("Safety setup","Warning triangle and clear instructions for you and your passengers.")],
 faqs=[("What problems can roadside assistance help with?","Flat battery, flat tyre, lockouts and minor stops, with recovery when the car cannot be fixed on the spot."),("How do I request help?","Call us or send your location pin and a short description on WhatsApp.")],
 related=["battery-jump-start","flat-tyre-assistance","car-lockout-service"], kw="المساعدة على الطريق | مساعدة الطريق | خدمة طوارئ على الطريق | مساعدة سيارة"),
}

# Extra text for the service pages: one detail paragraph, a short "what to tell us" list and a second photo.
MORE = {
"emergency-car-recovery": dict(detail="Whether the car stopped on a highway, in a car park or outside your home, the quickest way to get help is to call or send a WhatsApp location. We confirm the details, arrange a recovery truck and keep you informed until your vehicle is loaded and on its way.", tell=["Your location pin","Vehicle make, model and colour","What happened and where the car should go"], img="car-loading-ramp-towing"),
"vehicle-towing": dict(detail="Towing is for vehicles that cannot be driven safely: a failed engine, a broken gearbox, a damaged wheel or a car that simply will not start. We load the vehicle on a flatbed and carry it to the garage, dealership or address you give us.", tell=["Where the car is now","Where it needs to go","Make, model and whether it is automatic"], img="suv-flatbed-towing-dubai"),
"breakdown-recovery": dict(detail="A breakdown is stressful, especially in traffic or in the heat. Tell us what the car was doing before it stopped, such as warning lights, steam or a loud noise, and we decide whether recovery is needed or a quick fix on the spot is enough.", tell=["What the car did before it stopped","Your location and direction of travel","Where you would like it taken"], img="roadside-assistance-highway-breakdown"),
"accident-recovery": dict(detail="After a collision the priority is safety. Once you are safe and any reporting is done, we move the vehicle without making damage worse. Flatbed loading avoids turning damaged wheels or dragging a broken axle.", tell=["Where the vehicle is and whether it blocks the road","Which wheels or parts are damaged","The workshop or repair centre it should go to"], img="roadside-assistance-warning-triangle"),
"flatbed-towing": dict(detail="Loading is slow and controlled: the vehicle is lined up on the bed, strapped down at the wheels and checked before the truck moves. This matters most for low cars, automatics, all-wheel-drive vehicles and anything with damage.", tell=["Make, model and ground clearance","Whether the car rolls and steers","Pick-up and drop-off locations"], img="sedan-flatbed-towing-sunset"),
"luxury-car-transport": dict(detail="Moving a luxury car is about care and communication. We agree the pick-up, the drop-off and the loading method with you in advance, strap the vehicle on the flatbed and deliver it where you want it.", tell=["Make, model and any modifications","Pick-up and drop-off addresses","Preferred time for the move"], img="luxury-supercar-transport"),
"sports-exotic-car-transport": dict(detail="Sports and exotic cars sit low and have delicate bodywork. A flatbed with a gentle ramp angle and proper strapping keeps the car off its wheels and away from damage on the move.", tell=["Make and model","Whether the car is lowered or has a front splitter","Where it is going"], img="sports-car-towing"),
"suv-4x4-recovery": dict(detail="Large SUVs and 4x4s carry more weight and often have modifications such as bigger tyres, bull bars or roof racks. Tell us the details and we plan the truck and loading method to suit.", tell=["Make and model","Any lift kit, larger tyres or bull bar","Whether it is on the road or off it"], img="suv-flatbed-recovery"),
"recovery-to-garage": dict(detail="Booking a garage is easy; getting the car there is the hard part. We collect your vehicle from the roadside, a car park or your home and deliver it to the workshop of your choice.", tell=["The garage name or location","Where the car is now","Any time the garage opens or closes"], img="suv-towing-to-mechanic-garage"),
"recovery-to-mechanic": dict(detail="Many drivers trust one mechanic. If that is you, we take the car to him. A short note about the fault helps the mechanic get ready before the car arrives.", tell=["The mechanic's location","What the fault is","Where the car is now"], img="suv-flatbed-towing-dubai"),
"recovery-to-dealership": dict(detail="Warranty work, recalls and brand-specific servicing happen at the dealership. We transport the vehicle there on a flatbed so it arrives without extra kilometres on the clock.", tell=["The dealership or service centre","Your appointment time, if you have one","Whether you also need it returned"], img="luxury-supercar-transport"),
"desert-off-road-recovery": dict(detail="Sand changes fast. A vehicle that is stuck axle-deep needs a plan, not a hard pull. We ask about the terrain and your vehicle, then recover it with a winch or strap pull and bring it back to firm ground.", tell=["A location pin and a nearby landmark","How deep the wheels are in the sand","Photos of the vehicle and the terrain"], img="liwa-desert-strap-recovery"),
"winching-services": dict(detail="A winch lets us pull a vehicle that cannot be driven or reached by a truck. It is used for ditches, embankments, soft ground and tight spots, and the vehicle is loaded once it is somewhere safe.", tell=["What the vehicle is stuck on or in","How far it is from the road","Photos from two angles if possible"], img="liwa-4x4-winch-recovery"),
"commercial-vehicle-towing": dict(detail="When a van or pick-up stops, work stops too. We tow light commercial vehicles so deliveries and jobs can restart as soon as the vehicle is repaired.", tell=["Make, model and approximate weight","Whether it is loaded","Where it needs to go"], img="commercial-van-flatbed-closeup"),
"motorcycle-recovery": dict(detail="A motorcycle needs to stay upright and secure. We strap it to the flatbed with the right tie-downs so it travels without scratches or falls, whether it broke down or was in a small accident.", tell=["Make and model","Whether it rolls and the wheels turn","Where it is and where it must go"], img="motorcycle-strapped-closeup"),
"battery-jump-start": dict(detail='Most flat batteries are caused by lights left on, short trips or an ageing battery. A jump start often gets the car going. If it does not, the battery needs to be tested and replaced, at the garage or at your location.', tell=['Make and model', 'What happens when you turn the key', 'Where the car is parked'], img='battery-replacement-technician'),
"battery-replacement": dict(detail='Batteries wear out gradually. Slow starts, dim lights and warning lights are early signs. Our main focus is testing and replacing the battery at the garage, where the car can be checked properly, and we can also replace it at your location when the car and the spot allow it.', tell=['Make, model and year', 'How old the battery is, if you know', 'Where the car is and whether it still starts'], img='battery-jump-start-service'),
"flat-tyre-assistance": dict(detail='A flat tyre should not be driven on. If you have a good spare and a safe spot, we can fit it at the roadside. If not, we recover the car to the garage, where the tyre is inspected, repaired when it can be and replaced when it cannot.', tell=['Which tyre is flat', 'Your location and whether it is a safe spot', 'Tyre size and whether you have a spare'], img='tyre-change-service'),
"tyre-replacement": dict(detail='Worn tread, sidewall damage and age all mean a tyre needs replacing. Send your tyre size and car model and we reply with availability and a quote. Our main focus is fitting at the garage, where the car can be lifted and checked properly. We can also fit tyres at your location when the spot is safe and level, so tell us where you are.', tell=['Tyre size, for example 265/60 R18', 'How many tyres you need', 'Make and model, and where the car is'], img='tyre-change-service'),
"car-lockout-service": dict(detail="Locking your keys in the car is common and usually quick to solve. Tell us where you are and what car it is, and we advise the safest way to get you back inside without damage.", tell=["Make, model and year","Where the car is parked","A way to show the car is yours"], img="car-lockout-closeup"),
"roadside-assistance": dict(detail="Roadside assistance covers the small problems that stop a car: a flat battery, a flat tyre or a locked door. We help on the spot where we can, and recover the car when we cannot.", tell=["Your location","What the car is doing","Whether you are in a safe place"], img="car-lockout-technician"),
}

# Longer content for the service pages: steps, when to call, tips, what changes the quote, extra FAQs.
DEEP = {
"emergency-car-recovery": dict(
 steps=["Call or WhatsApp us","Share your pin and what happened","We confirm the plan and the truck","Your vehicle is loaded and delivered"],
 when=["The car will not start or has lost power","You are stuck on a highway or at the roadside","A warning light or smoke says it is unsafe to drive","A minor collision has left the car undriveable"],
 tips=["Switch on hazard lights and stay clear of traffic","Keep your phone charged and your location sharing on","Do not try to push the car on a busy road"],
 quote=["Distance between pick-up and drop-off","Size and weight of the vehicle","How easy the vehicle is to reach"],
 faq=[("Do I need to be with the car when you arrive?","It is best if you are there, or someone can hand over the keys. Tell us if that is not possible and we plan around it."),("Can you recover a car from a car park?","Yes. Tell us the car park, the level and any height limit so we plan the right equipment.")]),
"vehicle-towing": dict(
 steps=["Tell us where the car is","Tell us where it needs to go","We confirm the truck and send a quote","The car is loaded on the flatbed and delivered"],
 when=["The engine, gearbox or drivetrain has failed","A tyre, wheel or suspension is badly damaged","The car must reach a garage but cannot be driven","You want the vehicle moved without adding kilometres"],
 tips=["Note any warning lights before you call","Take valuables out of the car","Keep the keys and registration papers ready"],
 quote=["The distance of the move","Whether the car rolls and steers","Where the car is parked, such as a basement or an open road"],
 faq=[("What if my car is in a basement car park?","Tell us the ceiling height and the car model. We confirm whether we can reach it or need another approach."),("Can you tow an automatic car?","Yes. A flatbed carries the whole car, which is why we use it for automatics.")]),
"breakdown-recovery": dict(
 steps=["Tell us what the car did before it stopped","Share your location and direction of travel","We decide between a quick fix or recovery","The car is recovered to the garage you choose"],
 when=["The engine stops while driving","The car overheats or smokes","The gearbox will not engage a gear","The car starts but will not move"],
 tips=["Move to the edge of the road if you can do it safely","Do not open the bonnet if there is steam","Stay in a safe place away from traffic"],
 quote=["How far the garage is","Whether the car can be driven a short way","Time of day and traffic around the car"],
 faq=[("Should I try to drive the car to a garage?","If it overheats, loses power or makes a loud noise, stop. Driving further can cause more damage."),("Can you help if I am not sure what is wrong?","Yes. Describe what happened and we advise whether recovery or a quick fix is the right step.")]),
"accident-recovery": dict(
 steps=["Make sure everyone is safe and report as required","Call us with your location and the car damage","We bring a flatbed to the scene","The car is delivered to your repair centre"],
 when=["The car cannot be driven after a collision","Airbags have gone off or fluids are leaking","The wheels or steering are damaged","The car is blocking the lane"],
 tips=["Move people away from the road first","Take photos for your claim before the car is moved","Tell us which workshop your insurer wants"],
 quote=["Where the accident happened","How many vehicles need to move","Whether the car blocks traffic"],
 faq=[("Do I need to wait for the police before you move my car?","Follow the reporting steps that apply to you first. Tell us when you are ready and we arrange the move."),("Can you recover more than one damaged vehicle?","Tell us how many vehicles and their size and we confirm what we can arrange.")]),
"flatbed-towing": dict(
 steps=["Tell us the vehicle and ground clearance","We choose the right flatbed and loading angle","The car is aligned and strapped down","It is carried to the destination and unloaded"],
 when=["The car is low, luxury or sporty","It is automatic or all-wheel drive","It has accident damage","You want the safest method, whatever the distance"],
 tips=["Tell us if the car has a front splitter or low skirts","Leave the parking brake off if the car rolls","Take photos of the car before loading"],
 quote=["Distance and route","Number and size of vehicles","Loading difficulty"],
 faq=[("Is a flatbed better for long distances?","Yes. All wheels stay off the road, so there is no extra wear on the car during a long move."),("Can you carry a car that does not roll?","Often yes, with a winch to load it. Tell us what is wrong so we can plan.")]),
"luxury-car-transport": dict(
 steps=["Tell us the model and any modifications","We agree the pick-up and drop-off","The car is loaded slowly and strapped down","It is delivered and you check it on arrival"],
 when=["You are moving a car to a showroom or exhibition","A high-value car has broken down","You want to avoid driving a new or collectible car","You need the car moved between homes or garages"],
 tips=["Photograph the car before it is loaded","Remove loose items from inside the car","Tell us the keyless-entry details if the car is locked"],
 quote=["Distance","Vehicle size and special loading needs","Time slot and access to the pick-up spot"],
 faq=[("Can I watch the loading?","Yes. Tell us if you will be there and we plan the pick-up time with you."),("Can you move a car to an event?","Share the date and venue and we confirm whether we can help.")]),
"sports-exotic-car-transport": dict(
 steps=["Share the make, model and ride height","We plan a low-angle loading approach","The car is secured on the flatbed","It is delivered carefully and unloaded"],
 when=["A supercar has stopped or has a warning light","You are going to a track day or show","The car is too low for an ordinary ramp","You are moving a car after servicing"],
 tips=["Tell us if the car has adjustable suspension","Turn off the engine and remove the key from the ignition for loading","Keep winter or storage covers off during the move"],
 quote=["Distance","How low the car is","Time and access"],
 faq=[("Do you use a low-angle ramp?","We plan the loading method around the ride height you tell us. Share the details and we confirm."),("Can you move more than one car?","Tell us how many and we confirm what we can arrange.")]),
"suv-4x4-recovery": dict(
 steps=["Tell us the model and any modifications","We choose a truck that suits the weight","The vehicle is loaded and strapped down","It is delivered to your chosen address"],
 when=["A large SUV breaks down on the road","The 4x4 has a flat or damaged tyre","The vehicle is stuck at the road edge","You need a 4x4 moved to a workshop"],
 tips=["Tell us about roof racks, bull bars or lift kits","Note your tyre size if a tyre is the issue","Keep recovery points free of accessories"],
 quote=["Vehicle weight and size","Distance","Whether it is on the road or off it"],
 faq=[("Do you recover vehicles with big tyres?","Yes, tell us the size so we plan the loading."),("What if my 4x4 is stuck in sand?","See our desert and off-road recovery, or send your pin and photos and we advise.")]),
"recovery-to-garage": dict(
 steps=["Tell us which garage","Share where the car is now","We confirm a collection time","The car is delivered to the workshop"],
 when=["You booked a repair but the car cannot be driven","The car has an urgent fault","You want to avoid driving a damaged car","You prefer a particular workshop"],
 tips=["Confirm the garage is open when we arrive","Leave a note of the fault with the key","Remove personal items from the car"],
 quote=["Distance to the garage","Access at the pick-up and drop-off","Time of day"],
 faq=[("Can you drop the car after working hours?","Tell us the garage's arrangements and we plan the drop-off."),("Can you collect it again after the repair?","Yes. Tell us when you book the first move.")]),
"recovery-to-mechanic": dict(
 steps=["Send the mechanic's location","Tell us the fault","We collect the car","It is delivered to your mechanic"],
 when=["You trust one mechanic and want the car there","The car has an unusual fault","You want a second opinion","The car cannot be driven to him safely"],
 tips=["Call the mechanic first so he expects the car","Tell us any special parking instructions","Put the fault in writing for the mechanic"],
 quote=["Distance to the mechanic","Vehicle size","Where it is picked up from"],
 faq=[("Can you take my car to a mechanic outside the city?","Share the address and we confirm what we can do."),("Can you return the car after the repair?","Yes. Tell us when you request the first move.")]),
"recovery-to-dealership": dict(
 steps=["Tell us the dealership","Share your appointment time","We collect the car","It is delivered to the service centre"],
 when=["The car is under warranty","A recall needs attention","The dealership must diagnose the fault","You prefer manufacturer service"],
 tips=["Bring your service book or warranty details","Keep the keys and any key fob batteries ready","Tell the dealership the car arrives on a flatbed"],
 quote=["Distance","Vehicle size","Whether you need the car returned"],
 faq=[("Can you deliver the car to the dealership's service entrance?","Share the branch and we plan the drop-off."),("Can you return the car when the work is done?","Yes. Tell us the date when you request the first move.")]),
"desert-off-road-recovery": dict(
 steps=["Send your pin, vehicle and photos","We confirm what is possible and with what equipment","Your vehicle is winched or pulled to firm ground","It is checked and, if needed, loaded on a flatbed"],
 when=["The wheels have sunk into soft sand","The vehicle is stuck on a dune slope","The vehicle is high-centred","You have lost traction off the road"],
 tips=["Stop spinning the wheels to avoid digging in","Stay with the vehicle and keep water with you","Do not try to dig it out alone on a hot day"],
 quote=["Distance from the nearest road","How deep the vehicle is stuck","Terrain and access"],
 faq=[("How do you reach me in the desert?","Send a location pin and a nearby landmark. We confirm how to reach you."),("Is it safe to stay in the vehicle?","In the heat, stay in the shade near the vehicle with water and your phone, and do not walk away.")]),
"winching-services": dict(
 steps=["Tell us what the vehicle is stuck on","We check access and equipment","The vehicle is winched to a safe point","It is loaded or driven away"],
 when=["The vehicle is off the road or in a ditch","It is on an embankment","The ground is soft or muddy","A truck cannot reach it directly"],
 tips=["Do not stand near the winch line","Switch off the engine and put the car in park","Take photos from two angles"],
 quote=["Distance from the road","How the vehicle sits","Ground conditions"],
 faq=[("Can winching damage my car?","We use proper recovery points and straps. Tell us the condition of the car so we plan carefully."),("Do you tow after winching?","If the vehicle cannot be driven, we load it on a flatbed once it is on firm ground.")]),
"commercial-vehicle-towing": dict(
 steps=["Tell us the vehicle and load","We confirm the right truck","The vehicle is loaded and strapped down","It is delivered to your workshop or yard"],
 when=["A delivery van stops mid-route","A pick-up cannot start","A work vehicle has a mechanical fault","You need a vehicle moved between sites"],
 tips=["Tell us if goods are inside","Remove sensitive goods if possible","Share the weight if you know it"],
 quote=["Vehicle weight and size","Distance","Access at the yard or site"],
 faq=[("Do you tow vehicles carrying goods?","Please tell us in advance so we plan the right equipment."),("Do you offer regular towing for fleets?","Contact us with your needs and we discuss what is possible.")]),
"motorcycle-recovery": dict(
 steps=["Tell us the bike and where it is","We confirm a flatbed with tie-downs","The bike is secured upright","It is delivered to your workshop or home"],
 when=["The bike will not start","It has a puncture or mechanical fault","It has fallen or had a small accident","You want it moved without riding"],
 tips=["Turn off the fuel tap if the bike has one","Remove loose luggage","Tell us if the bike has a low fairing or is lowered"],
 quote=["Distance","Bike size and weight","Where it is parked"],
 faq=[("Can you carry a heavy touring bike?","Tell us the make and model and we confirm."),("Can you take more than one bike?","Tell us how many and we confirm what we can arrange.")]),
"battery-jump-start": dict(
 steps=['Tell us what the car does when you turn the key', 'We confirm if a jump start can work', 'The car is jump started if possible', 'If not, we replace the battery or recover the car'],
 when=['The car clicks but does not start', 'The lights and dashboard are dim', 'The car sat unused for days', 'The battery is old'],
 tips=['Turn off lights and air conditioning before the jump', 'Do not keep trying the key repeatedly', 'After a jump start, drive for a while so the battery recharges'],
 quote=['Where the car is', 'Time of day', 'Whether the battery needs replacing'],
 faq=[('How long should I drive after a jump start?', 'Drive for a good while so the alternator recharges the battery. If it fails again, the battery likely needs replacing.'), ('What if the jump start does not work?', 'The battery may be dead or the problem may be elsewhere. We replace it, or recover the car to the garage.')]),
"battery-replacement": dict(
 steps=['Send your car make, model and year', 'We reply with availability and a quote', 'Choose garage or on-site replacement', 'The battery is tested and replaced'],
 when=['The car starts slowly', 'The dashboard battery light is on', 'The car keeps going flat', 'The battery is several years old'],
 tips=['Note the age of the battery if you know it', 'Turn off lights and accessories', 'Tell us about start-stop or hybrid systems'],
 quote=['Battery type, size and brand', 'Garage or on-site replacement', 'Whether the car needs recovery'],
 faq=[('Which battery brands can I ask about?', 'The brands shown on this page. Availability and prices are confirmed on enquiry.'), ('Do some cars need garage replacement?', 'Cars with start-stop, hybrid or coded batteries are often best done at the garage. Tell us the model and we advise.')]),
"flat-tyre-assistance": dict(
 steps=['Tell us your location and which tyre is flat', 'We confirm roadside help or recovery', 'We fit the spare or recover the car', 'The tyre is repaired or replaced'],
 when=['A tyre is flat or losing pressure', 'A nail or cut is in the tread', 'A sidewall bulge appeared', 'You cannot drive safely on the tyre'],
 tips=['Move to a safe, flat spot away from traffic', 'Do not drive far on a flat tyre', 'Check that your spare has enough pressure'],
 quote=['Whether we fit a spare or replace the tyre', 'Tyre size and brand if replaced', 'Distance if the car is recovered to the garage'],
 faq=[('Do you bring a tyre to the roadside?', 'Tell us the tyre size and your location and we confirm what we can bring.'), ('Can every flat tyre be repaired?', 'No. Damage to the sidewall usually means replacement.')]),
"tyre-replacement": dict(
 steps=['Send your tyre size and car model', 'We reply with availability and a quote', 'Choose garage fitting or fitting at your location', 'The tyres are fitted and checked'],
 when=['The tread is worn', 'A tyre is damaged beyond repair', 'The tyres are old or cracked', 'You want a different tyre type'],
 tips=['Read the size on the sidewall', 'Replace tyres on the same axle as a pair where possible', 'At the roadside, move to a safe, flat spot away from traffic'],
 quote=['Tyre size and brand', 'Number of tyres', 'Whether we fit at the garage or at your location'],
 faq=[('Which is better, the garage or my location?', 'For a full set or a full check, the garage is best. For a single damaged tyre, fitting at your location can save a trip. Ask us and we quote both.'), ('Do you balance the wheels?', 'Ask us when you enquire and we confirm what is included.')]),
"car-lockout-service": dict(
 steps=["Tell us the car and your location","We ask you to confirm the car is yours","We advise the safest way to get in","You are back in the car"],
 when=["The keys are inside the locked car","The key fob battery is dead","The key is lost","A child or pet is locked inside"],
 tips=["If a child or pet is inside in the heat, call emergency services first","Check the other doors and the boot release","Do not break a window yourself"],
 quote=["Car type","Location","Time of day"],
 faq=[("What if a child or pet is locked in the car?","Call emergency services immediately, then call us."),("Will my car be damaged?","We choose the method carefully. Tell us the car model so we plan accordingly.")]),
"roadside-assistance": dict(
 steps=["Describe the problem","We suggest the quickest fix","We help on the spot where possible","If not, we recover the car"],
 when=["Flat battery","Flat tyre","Locked keys","A car that will not start and you are not sure why"],
 tips=["Stay safe and away from traffic","Put a warning triangle behind the car if you have one","Share your location pin"],
 quote=["What the problem is","Where you are","Whether recovery is needed"],
 faq=[("Do you replace tyres or batteries at the roadside?","Yes, where it is safe and practical. Our main focus is the garage, so for bigger jobs we recover your car there. Tell us your location and we confirm."),("Which problems can you fix on the spot?","Often a jump start or lockout. Describe it and we advise.")]),
}
