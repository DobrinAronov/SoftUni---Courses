from project.hardware.hardware import Hardware
from project.hardware.heavy_hardware import HeavyHardware
from project.hardware.power_hardware import PowerHardware
from project.software.express_software import ExpressSoftware
from project.software.light_software import LightSoftware
from project.software.software import Software


class System:
    _hardware: list[Hardware] = []
    _software: list[Software] = []

    @staticmethod
    def register_power_hardware(name: str, capacity: int, memory: int) -> None:
        new_power_hardware = PowerHardware(name, capacity, memory)
        System._hardware.append(new_power_hardware)

    @staticmethod
    def register_heavy_hardware(name: str, capacity: int, memory: int) -> None:
        new_heavy_hardware = HeavyHardware(name, capacity, memory)
        System._hardware.append(new_heavy_hardware)

    @staticmethod
    def register_express_software(hardware_name: str, name: str,
                                  capacity_consumption: int, memory_consumption: int) -> str | None:

        found_hardware = System.find_object_by_name(hardware_name, System._hardware)
        if found_hardware is None:
            return "Hardware does not exist"

        new_express_software = ExpressSoftware(name, capacity_consumption, memory_consumption)
        found_hardware.install(new_express_software)

        System._software.append(new_express_software)

    @staticmethod
    def register_light_software(hardware_name: str, name: str,
                                capacity_consumption: int, memory_consumption: int) -> str | None:

        found_hardware = System.find_object_by_name(hardware_name, System._hardware)
        if found_hardware is None:
            return "Hardware does not exist"

        new_light_software = LightSoftware(name, capacity_consumption, memory_consumption)
        found_hardware.install(new_light_software)

        System._software.append(new_light_software)

    @staticmethod
    def release_software_component(hardware_name: str, software_name: str) -> str | None:
        found_hardware = System.find_object_by_name(hardware_name, System._hardware)
        found_software = System.find_object_by_name(software_name, System._software)

        if not (found_hardware and found_software and (found_software in found_hardware.software_components)):
            return "Some of the components do not exist"

        found_hardware.uninstall(found_software)
        System._software.remove(found_software)

    @staticmethod
    def analyze() -> str:
        total_hardware_memory = sum(h.memory for h in System._hardware)
        total_software_memory = sum(s.memory_consumption for s in System._software)

        total_hardware_capacity = sum(h.capacity for h in System._hardware)
        total_software_capacity = sum(s.capacity_consumption for s in System._software)

        return (f"System Analysis\n"
                f"Hardware Components: {len(System._hardware)}\n"
                f"Software Components: {len(System._software)}\n"
                f"Total Operational Memory: {total_software_memory} / {total_hardware_memory}\n"
                f"Total Capacity Taken: {total_software_capacity} / {total_hardware_capacity}")

    @staticmethod
    def system_split() -> str:
        output = []
        for hardware in System._hardware:
            output.append(f"Hardware Component - {hardware.name}\n"
                          f"Express Software Components: {len([s for s in hardware.software_components if s.software_type == 'Express'])}\n"
                          f"Light Software Components: {len([s for s in hardware.software_components if s.software_type == 'Light'])}\n"
                          f"Memory Usage: {sum(s.memory_consumption for s in hardware.software_components)} / {hardware.memory}\n"
                          f"Capacity Usage: {sum(s.capacity_consumption for s in hardware.software_components)} / {hardware.capacity}\n"
                          f"Type: {hardware.hardware_type}\n"
                          f"Software Components: {', '.join([s.name for s in hardware.software_components]) if hardware.software_components else 'None'}")

        return '\n'.join(output)

    # Help method
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)
