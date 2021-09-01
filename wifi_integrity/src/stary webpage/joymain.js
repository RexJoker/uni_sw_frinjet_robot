var ROS_app = new Vue({
    el: '#ROS_app',
    data: {
        status: false,
        connecting: false,
        ros: null,
        logs: [],
        topic: null,
        ros_addr: 'ws://192.168.43.186:9090',
        message: null,
        joy_x: null,
        joy_y: null
    },
    methods: {
        connect: function () {
            this.connecting = true
            this.ros = new ROSLIB.ros({url: this.ros_addr})
            this.ros.on('connection', () => {
                this.status = true
                this.connecting = false
            })
            this.ros.on('error', (error) => {
                this.logs.unshift((new Date()).toTimeString() + ` - Error: ${error}`)
                this.status = false
                this.connecting = false
            })
            this.ros.on('close', () => {
                this.status = false
                this.connecting = false
            })
        },
        disconnect: function(){
            this.ros.close()
        },
        setTopic: function() {
            this.topic = new ROSLIB.Topic({
                ros: this.ros,
                name: '/wifi_topic',
                messageType: 'std_msgs/String'
            })
        },
        /*
        send_msg: function() {
            this.message = new ROSLIB.Message({data:`${this.joy_x};${this.joy_y}`}),
            this.setTopic(),
            this.topic.publish(this.message)
        }
        */
    },
    mounted(){},
})
//Joystick
/*
class JoystickController
{
    // stickID: ID of HTML element (representing joystick) that will be dragged
    // maxDistance: maximum amount joystick can move in any direction
    // deadzone: joystick must move at least this amount from origin to register value change
    constructor( stickID, maxDistance, deadzone )
    {
        this.id = stickID;
        let stick = document.getElementById(stickID);

        // location from which drag begins, used to calculate offsets
        this.dragStart = null;

        // track touch identifier in case multiple joysticks present
        this.touchId = null;
        
        this.active = false;
        this.value = { x: 0, y: 0 }; 
        this.x_msg = 0;
        this.y_msg = 0;

        let self = this;

        function handleDown(event)
        {
            self.active = true;

            // all drag movements are instantaneous
            stick.style.transition = '0s';

            // touch event fired before mouse event; prevent redundant mouse event from firing
            event.preventDefault();

            if (event.changedTouches)
                self.dragStart = { x: event.changedTouches[0].clientX, y: event.changedTouches[0].clientY };
            else
                self.dragStart = { x: event.clientX, y: event.clientY };

            // if this is a touch event, keep track of which one
            if (event.changedTouches)
                self.touchId = event.changedTouches[0].identifier;
        }
        
        function handleMove(event) 
        {
            if ( !self.active ) return;

            // if this is a touch event, make sure it is the right one
            // also handle multiple simultaneous touchmove events
            let touchmoveId = null;
            if (event.changedTouches)
            {
                for (let i = 0; i < event.changedTouches.length; i++)
                {
                    if (self.touchId == event.changedTouches[i].identifier)
                    {
                        touchmoveId = i;
                        event.clientX = event.changedTouches[i].clientX;
                        event.clientY = event.changedTouches[i].clientY;
                    }
                }

                if (touchmoveId == null) return;
            }

            const xDiff = event.clientX - self.dragStart.x;
            const yDiff = event.clientY - self.dragStart.y;
            const angle = Math.atan2(yDiff, xDiff);
            const distance = Math.min(maxDistance, Math.hypot(xDiff, yDiff));
            const xPosition = distance * Math.cos(angle);
            const yPosition = distance * Math.sin(angle);

            // move stick image to new position
            stick.style.transform = `translate3d(${xPosition}px, ${yPosition}px, 0px)`;

            // deadzone adjustment
            const distance2 = (distance < deadzone) ? 0 : maxDistance / (maxDistance - deadzone) * (distance - deadzone);
            const xPosition2 = distance2 * Math.cos(angle);
            const yPosition2 = distance2 * Math.sin(angle);
            const xPercent = parseFloat((xPosition2 / maxDistance).toFixed(4));
            const yPercent = parseFloat((yPosition2 / maxDistance).toFixed(4));
            
            self.value = { x: xPercent, y: yPercent };
            self.x_msg = xPercent
            self.y_msg = yPercent
          }

        function handleUp(event) 
        {
            if ( !self.active ) return;

            // if this is a touch event, make sure it is the right one
            if (event.changedTouches && self.touchId != event.changedTouches[0].identifier) return;

            // transition the joystick position back to center
            stick.style.transition = '.2s';
            stick.style.transform = `translate3d(0px, 0px, 0px)`;

            // reset everything
            self.value = { x: 0, y: 0 };
            self.x_msg = 0
            self.y_msg = 0
            self.touchId = null;
            self.active = false;
        }

        stick.addEventListener('mousedown', handleDown);
        stick.addEventListener('touchstart', handleDown);
        document.addEventListener('mousemove', handleMove, {passive: false});
        document.addEventListener('touchmove', handleMove, {passive: false});
        document.addEventListener('mouseup', handleUp);
        document.addEventListener('touchend', handleUp);
    }
}
let joystick1 = new JoystickController("stick1", 64, 8)

function update()
{
    document.getElementById("status1").innerText = "Joystick 1: " + JSON.stringify(joystick1.value);
    if (ROS_app.status)
    {
        ROS_app.joy_x = joystick1.x_msg
        ROS_app.joy_y = joystick1.y_msg
        ROS_app.send_msg()
    }
}

function loop()
{
requestAnimationFrame(loop);
update();
}

loop();
*/