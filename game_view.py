import arcade
import os


folder = os.path.dirname(os.path.abspath(__file__))
tilemap_path = os.path.join(folder, "new map.tmx")

FRICTION=1.0 
PLAYER_MASS=2.0
MAX_SPEED=200

class GameView(arcade.View):
    """ Represents a view inside of a Window """

    def __init__(self):
        """ Handles what to do when this view is created """
        super().__init__()

        
        
        
    # 
    #
    def on_show_view(self):
        """ Handles what to do when the window switches to this view """
        self.background_color = arcade.color.AZURE
        self.player=arcade.Sprite("assets/normal.png", scale=1)
        self.player.position=self.center
        self.player_list=arcade.SpriteList()
        self.player_list.append(self.player)
        self.keys=set()
        self.tilemap = arcade.TileMap(tilemap_path)
        self.physics = arcade.PymunkPhysicsEngine()
        self.physics.add_sprite(
            self.player,
            PLAYER_MASS,
            FRICTION,
            moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF,
            body_type=arcade.PymunkPhysicsEngine.DYNAMIC
        )

        self.physics.add_sprite_list(
            self.tilemap.sprite_lists["walls"],
            body_type=arcade.PymunkPhysicsEngine.STATIC
        )

        self.camera = arcade.Camera2D()
        self.camera.zoom = 2


    #
    #
    def on_hide_view(self):
        """ Handles what to do when the window switches away from this view """
        
    #
    #
    def on_draw(self):
        """ Handles drawing object each frame """

        self.clear()
        self.camera.use()

        for layer in self.tilemap.sprite_lists:
            self.tilemap.sprite_lists[layer].draw()

        
        self.player_list.draw()
        
    #
    #
    def on_update(self, delta_time):
        """ Handles updating objects each frame """
        force = (0,0)
        if arcade.key.W in self.keys:
            force= (0,10)
        if arcade.key.S in self.keys:
            force= (0,-10)
        if arcade.key.A in self.keys:
            force= (0,-10)
        if arcade.key.D in self.keys:
            force= (0,-10)

        self.physics.apply_force(self.player,force)
        self.physics.step(delta_time)
        self.camera.position = self.player.position
        
    #
    #
    def on_key_press(self, symbol: int, modifiers: int):
        """ Handles what to do when a key is initially pressed """
        self.keys.add(symbol)

    #
    #
    def on_key_release(self, symbol: int, modifiers: int):
        """ Handles what to do when a key is released. See arcade.key """
        self.keys.discard(symbol)
        
    #
    #
    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int):
        """ Handles what to do when the mouse is moved. See arcade.key """
        
        
    #
    #
    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int):
        """ Handles what to do when a button on the mouse is pressed. """
        
        
    #
    #
    def on_mouse_released(self, x: int, y: int, button: int, modifiers: int):
        """ Handles what to do when a button on the mouse is released """
        
        
    #
    #
    def on_mouse_scroll(self, x: int, y: int, scroll_x: int, scroll_y: int):
        """ Handles what to do when the scroll wheel is used """
        
        
    #
    #
    def on_mouse_enter(self, x: int, y: int):
        """ Handles what to do when the mouse enters the window area """
        
        
    #
    #
    def on_mouse_leave(self, x: int, y: int):
        """ Handles what to do when the mouse leaves the window area """
        
        
        
        
        
if __name__ == "__main__":
    import main
    main.main()