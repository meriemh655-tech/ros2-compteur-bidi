import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class NoeudA(Node):

    def __init__(self):
        super().__init__('noeud_a')

        # Publisher : envoie le compteur à noeud_b
        self.publisher_ = self.create_publisher(Int32, '/compteur', 10)

        # Subscriber : reçoit la valeur doublée de noeud_b
        self.subscription = self.create_subscription(
            Int32,
            '/compteur_double',
            self.callback_retour,
            10
        )

        # Timer : incrémente et publie toutes les secondes
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.compteur = 0

        self.get_logger().info('Noeud A démarré !')

    def timer_callback(self):
        self.compteur += 1
        msg = Int32()
        msg.data = self.compteur
        self.publisher_.publish(msg)
        self.get_logger().info(f'[A] Envoyé → {msg.data}')

    def callback_retour(self, msg):
        self.get_logger().info(f'[A] Reçu en retour (x2) → {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = NoeudA()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
