#include <rclcpp/rclcpp.hpp>
#include "plan_env/sdf_map.h"

int main(int argc, char** argv){
    rclcpp::init(argc,argv);

    auto node = std::make_shared<rclcpp::Node>("esdf_map_node");
    auto esdf_map = std::make_shared<SDFMap>();

    esdf_map->initMap(node);

    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}
